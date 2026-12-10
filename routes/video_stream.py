"""Live conversion for gallery videos, Jellyfin style: nothing is stored.

The viewer plays the original whenever the device can. When it can't (or the user picks 720p), ffmpeg converts on the fly to
fragmented H.264 MP4 and pipes it straight into the response; seeking starts a new stream at the wanted second."""
import json, subprocess, threading

HDR = ('smpte2084', 'arib-std-b67')
_slots = threading.Semaphore(3)      # live conversions at once
_probes = {}


def probe(src):
    st = src.stat()
    key = (str(src), st.st_mtime_ns, st.st_size)
    if key not in _probes:
        try:
            r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                'stream=codec_name,width,height,pix_fmt,color_transfer,avg_frame_rate:format=duration',
                                '-of', 'json', str(src)], capture_output=True, text=True, timeout=30)
            j = json.loads(r.stdout)
            s = j['streams'][0]
            num, _, den = str(s.get('avg_frame_rate') or '0/1').partition('/')
            _probes[key] = {'codec': s.get('codec_name'), 'short': min(s.get('width') or 0, s.get('height') or 0),
                            'ten': '10' in str(s.get('pix_fmt')), 'hdr': s.get('color_transfer') in HDR,
                            'fps': float(num) / float(den or 1) if float(den or 1) else 0,
                            'dur': float(j.get('format', {}).get('duration') or 0)}
        except Exception:
            return None
    return _probes[key]


def command(src, info, start=0):
    vf = []
    if info['fps'] > 31:
        vf.append('fps=30')
    if info['short'] > 720:
        vf.append("scale=w='if(gt(iw,ih),-2,720)':h='if(gt(iw,ih),720,-2)':flags=fast_bilinear")
    if info['hdr']:                                    # tone-map, or HDR looks grey and washed out
        vf.append('zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv')
    vf.append('format=yuv420p')
    return ['ffmpeg', '-v', 'error', '-nostdin', '-ss', f'{start:.2f}', '-i', str(src), '-map', '0:v:0', '-map', '0:a:0?',
            '-vf', ','.join(vf), '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '24', '-maxrate', '4M', '-bufsize', '8M',
            '-g', '30', '-c:a', 'aac', '-b:a', '128k', '-ac', '2',
            '-movflags', 'frag_keyframe+empty_moov+default_base_moof', '-f', 'mp4', 'pipe:1']


def stream(src, info, start=0):
    """Generator of MP4 bytes. ffmpeg is killed as soon as the viewer goes away; a paused viewer just blocks the pipe."""
    if not _slots.acquire(timeout=5):
        return
    p = None
    try:
        p = subprocess.Popen(command(src, info, start), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        while True:
            chunk = p.stdout.read1(65536)
            if not chunk:
                break
            yield chunk
    finally:
        if p:
            p.kill()
            p.wait()
        _slots.release()
