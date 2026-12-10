"""Gallery live conversion: the ffmpeg command, and the routes."""
from routes import video_stream

PHONE = {'codec': 'hevc', 'short': 2160, 'ten': True, 'hdr': True, 'pq': True, 'fps': 60.0, 'dur': 5.0}


def test_converts_to_a_pipe_from_the_wanted_second(tmp_path):
    cmd = video_stream.command(tmp_path / 'a.mp4', PHONE, 12.5)
    assert cmd[-1] == 'pipe:1' and cmd[cmd.index('-ss') + 1] == '12.50'
    vf = cmd[cmd.index('-vf') + 1]
    assert vf.startswith('fps=30,') and '720' in vf and 'tonemap' in vf
    plain = video_stream.command(tmp_path / 'a.mp4', {**PHONE, 'short': 720, 'hdr': False, 'fps': 30.0})
    assert plain[plain.index('-vf') + 1] == 'format=yuv420p'


def test_graphics_chip_command_and_fallback(tmp_path, monkeypatch):
    cmd = video_stream.gpu_command(tmp_path / 'a.mp4', PHONE, 3)
    vf = cmd[cmd.index('-vf') + 1]
    assert 'scale_vaapi' in vf and 'tonemap_vaapi' in vf and cmd[-1] == 'pipe:1'
    monkeypatch.setattr(video_stream, 'GPU_DEVICE', str(tmp_path / 'no-chip'))
    assert not video_stream.gpu_usable(PHONE)


def test_video_routes_reject_non_videos_and_traversal(client, auth_headers):
    for ep in ('video', 'stream'):
        r = client.get('/api/gallery/' + ep, query_string={'path': '../../etc/passwd'}, headers=auth_headers)
        assert r.status_code == 404
