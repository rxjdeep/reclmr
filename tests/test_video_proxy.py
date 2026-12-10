"""Gallery playback copies: which videos need one, and the ffmpeg command for them."""
from routes import video_proxy

PHONE = {'codec': 'hevc', 'short': 2160, 'hdr': True, 'fps': 60.0, 'dur': 5.0, 'rate': 75_000_000}
LIGHT = {'codec': 'h264', 'short': 1080, 'hdr': False, 'fps': 30.0, 'dur': 5.0, 'rate': 8_000_000}


def test_only_heavy_or_unplayable_videos_get_a_copy():
    assert video_proxy.needs_copy(PHONE)
    assert not video_proxy.needs_copy(LIGHT)
    assert video_proxy.needs_copy({**LIGHT, 'codec': 'hevc'})
    assert video_proxy.needs_copy({**LIGHT, 'rate': 60_000_000})


def test_phone_video_is_scaled_and_tone_mapped(tmp_path):
    vf = video_proxy.command(tmp_path / 'a.mp4', tmp_path / 'b.mp4', PHONE)
    vf = vf[vf.index('-vf') + 1]
    assert vf.startswith('fps=30,') and '720' in vf and 'tonemap' in vf
    plain = video_proxy.command(tmp_path / 'a.mp4', tmp_path / 'b.mp4', {**LIGHT, 'short': 720})
    assert plain[plain.index('-vf') + 1] == 'format=yuv420p'


def test_video_routes_reject_non_videos_and_traversal(client, auth_headers):
    for ep in ('video', 'video-copy'):
        r = client.get('/api/gallery/' + ep, query_string={'path': '../../etc/passwd'}, headers=auth_headers)
        assert r.status_code == 404
