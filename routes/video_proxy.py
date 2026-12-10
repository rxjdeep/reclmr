"""Light playback copies of gallery videos.

Phone cameras record HEVC HDR at 4K / 75 Mbit/s, which most browsers can't decode and no mobile link can stream. Videos like
that get a 720p H.264 SDR copy: made ahead of time in the background, or at once when somebody opens one that isn't ready."""
import hashlib, json, shutil, subprocess, threading
from collections import deque
from pathlib import Path

MIN_FREE = 5 * 1024 ** 3        # background work stops before the disk gets tight
HDR = ('smpte2084', 'arib-std-b67')

_cond = threading.Condition()
_want, _back = deque(), deque()  # somebody is waiting / made ahead of time
_jobs = {}                       # copy path -> {'src': Path, 'out': Path, 'state': queued|running|error, 'pct': int}
_probes = {}
_workers = []


def probe(src):
    st = src.stat()
    key = (str(src), st.st_mtime_ns, st.st_size)
    if key not in _probes:
        try:
            r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                'stream=codec_name,width,height,color_transfer,avg_frame_rate:format=duration,bit_rate',
                                '-of', 'json', str(src)], capture_output=True, text=True, timeout=30)
            j = json.loads(r.stdout)
            s, f = j['streams'][0], j.get('format', {})
            num, _, den = str(s.get('avg_frame_rate') or '0/1').partition('/')
            _probes[key] = {'codec': s.get('codec_name'), 'short': min(s.get('width') or 0, s.get('height') or 0),
                            'hdr': s.get('color_transfer') in HDR, 'fps': float(num) / float(den or 1) if float(den or 1) else 0,
                            'dur': float(f.get('duration') or 0), 'rate': int(f.get('bit_rate') or 0)}
        except Exception:
            return None
    return _probes[key]


def needs_copy(info):
    """False when the original already plays everywhere and is light enough to stream."""
    return not (info['codec'] in ('h264', 'vp8', 'vp9') and not info['hdr'] and info['short'] <= 1088 and info['rate'] <= 25_000_000)


def copy_path(src, folder):
    st = src.stat()
    return folder / (hashlib.md5(f'{src}:{st.st_mtime_ns}:{st.st_size}'.encode()).hexdigest()[:20] + '.mp4')


def command(src, out, info):
    vf = []
    if info['fps'] > 31:
        vf.append('fps=30')
    if info['short'] > 720:
        vf.append("scale=w='if(gt(iw,ih),-2,720)':h='if(gt(iw,ih),720,-2)':flags=fast_bilinear")
    if info['hdr']:                                    # tone-map, or HDR looks grey and washed out
        vf.append('zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv')
    vf.append('format=yuv420p')
    return ['ffmpeg', '-v', 'error', '-y', '-nostdin', '-i', str(src), '-map', '0:v:0', '-map', '0:a:0?', '-vf', ','.join(vf),
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-maxrate', '3M', '-bufsize', '6M', '-g', '60',
            '-c:a', 'aac', '-b:a', '128k', '-ac', '2', '-movflags', '+faststart', '-progress', 'pipe:1', str(out)]


def _make(job, background):
    src, out = job['src'], job['out']
    info = probe(src)
    if info is None:
        return False
    if not needs_copy(info):
        return True
    out.parent.mkdir(parents=True, exist_ok=True)
    part = out.with_suffix('.part.mp4')
    cmd = (['nice', '-n', '15'] if background else []) + command(src, part, info)
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    for line in p.stdout:
        key, _, val = line.strip().partition('=')
        if key == 'out_time_us' and val.isdigit() and info['dur']:
            job['pct'] = min(99, int(int(val) / 10000 / info['dur']))
    if p.wait() == 0 and part.exists():
        part.replace(out)
        return True
    part.unlink(missing_ok=True)
    return False


def _run(queue, background):
    while True:
        with _cond:
            while not queue:
                _cond.wait()
            job = _jobs.get(queue.popleft())
            if not job or job['state'] != 'queued':
                continue
            if background and shutil.disk_usage(job['out'].parent.parent).free < MIN_FREE:
                _jobs.pop(str(job['out']), None)
                continue
            job['state'] = 'running'
        try:
            ok = _make(job, background)
        except Exception:
            ok = False
        with _cond:
            if ok:
                _jobs.pop(str(job['out']), None)
            else:
                job['state'] = 'error'


def _start():
    if not _workers:
        for queue, background in ((_want, False), (_back, True)):
            t = threading.Thread(target=_run, args=(queue, background), daemon=True)
            _workers.append(t)
            t.start()


def request(src, folder):
    """('ready', 100) once the copy exists, else queue it ahead of everything and report progress."""
    out = copy_path(src, folder)
    if out.exists():
        return 'ready', 100
    folder.mkdir(parents=True, exist_ok=True)
    with _cond:
        _start()
        job = _jobs.setdefault(str(out), {'src': src, 'out': out, 'state': 'queued', 'pct': 0})
        if job['state'] == 'queued':
            _want.appendleft(str(out))
            _cond.notify_all()
        return ('error' if job['state'] == 'error' else 'preparing'), job['pct']


def backfill(sources, folder):
    """Queue copies for videos that have none yet, in the order given (newest first)."""
    folder.mkdir(parents=True, exist_ok=True)
    with _cond:
        _start()
        for src in sources:
            try:
                out = copy_path(src, folder)
            except OSError:
                continue
            if not out.exists() and str(out) not in _jobs:
                _jobs[str(out)] = {'src': src, 'out': out, 'state': 'queued', 'pct': 0}
                _back.append(str(out))
        _cond.notify_all()
