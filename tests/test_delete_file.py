import pytest

import shared
from routes import drive, music


@pytest.fixture
def music_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(shared, 'MUSIC_DIR', tmp_path)
    monkeypatch.setattr(music, '_nd_conf', lambda: False)
    monkeypatch.setattr(music, '_APP_DIR', tmp_path / 'app')
    (tmp_path / 'app').mkdir()
    monkeypatch.setitem(drive._S, 'ok', True)
    music._deleted.clear()
    return tmp_path


def test_a_song_and_its_lyrics_file_are_deleted(client, auth_headers, music_dir):
    (music_dir / 'a.mp3').write_bytes(b'x')
    (music_dir / 'a.lrc').write_text('[00:01.00] hi')
    (music_dir / 'b.mp3').write_bytes(b'x')
    r = client.delete('/api/music/file/a.mp3', headers=auth_headers)
    assert r.status_code == 200
    assert not (music_dir / 'a.mp3').exists() and not (music_dir / 'a.lrc').exists()
    assert (music_dir / 'b.mp3').exists()                                       # nothing else is touched
    assert client.delete('/api/music/file/a.mp3', headers=auth_headers).status_code == 404


def test_only_music_inside_the_music_folder_can_be_deleted(client, auth_headers, music_dir, tmp_path_factory):
    (music_dir / 'notes.txt').write_text('keep')
    assert client.delete('/api/music/file/notes.txt', headers=auth_headers).status_code == 404
    outside = tmp_path_factory.mktemp('outside') / 'x.mp3'
    outside.write_bytes(b'x')
    assert client.delete('/api/music/file/../../%s' % outside, headers=auth_headers).status_code in (404, 308)
    assert outside.exists() and (music_dir / 'notes.txt').exists()
    sub = music_dir / 'sub'
    sub.mkdir()
    assert client.delete('/api/music/file/sub', headers=auth_headers).status_code == 404       # not a folder either
    assert sub.exists()


def test_nothing_is_deleted_while_the_drive_is_offline(client, auth_headers, music_dir, monkeypatch):
    (music_dir / 'a.mp3').write_bytes(b'x')
    monkeypatch.setitem(drive._S, 'ok', False)
    assert client.delete('/api/music/file/a.mp3', headers=auth_headers).status_code == 503
    assert (music_dir / 'a.mp3').exists()


def test_a_deleted_song_is_hidden_until_the_scan_has_caught_up():
    music._deleted.clear()
    music._deleted['x'] = __import__('time').time()
    out = music._hide_deleted({'tracks': [{'f': 'x'}, {'f': 'y'}]})
    assert [t['f'] for t in out['tracks']] == ['y']
    music._deleted['x'] = 0                                                        # long ago: Navidrome has caught up
    assert len(music._hide_deleted({'tracks': [{'f': 'x'}]})['tracks']) == 1
    music._deleted.clear()


def test_delete_needs_a_login(client):
    assert client.delete('/api/music/file/a.mp3').status_code == 401


def test_a_song_can_be_uploaded_once(client, auth_headers, music_dir):
    r = client.put('/api/music/upload?p=Artist/Album/01 - Song.flac', data=b'abc', headers=auth_headers)
    assert r.status_code == 200 and r.get_json() == {'ok': True, 'existed': False}
    assert (music_dir / 'Artist' / 'Album' / '01 - Song.flac').read_bytes() == b'abc'
    again = client.put('/api/music/upload?p=Artist/Album/01 - Song.flac', data=b'zzz', headers=auth_headers)
    assert again.get_json()['existed'] is True
    assert (music_dir / 'Artist' / 'Album' / '01 - Song.flac').read_bytes() == b'abc'      # never replaced
    assert not [f for f in (music_dir / 'Artist' / 'Album').iterdir() if f.name.startswith('.part-')]


def test_uploads_stay_inside_the_music_folder_and_are_music(client, auth_headers, music_dir, tmp_path_factory):
    for bad in ('../x.mp3', 'a/../../x.mp3', '/etc/x.mp3', 'a//b.mp3', '.hidden/x.mp3', 'a/notes.txt', 'a/x.exe', ''):
        assert client.put('/api/music/upload?p=' + bad, data=b'x', headers=auth_headers).status_code == 400, bad
    outside = tmp_path_factory.mktemp('outside')
    (music_dir / 'link').symlink_to(outside, target_is_directory=True)
    r = client.put('/api/music/upload?p=link/x.mp3', data=b'x', headers=auth_headers)
    assert r.status_code == 400 and not (outside / 'x.mp3').exists()                          # a symlink cannot lead out
    assert client.put('/api/music/upload?p=a/b.mp3', data=b'', headers=auth_headers).status_code in (400, 411, 413)


def test_upload_needs_a_login(client, music_dir):
    assert client.put('/api/music/upload?p=a/b.mp3', data=b'x').status_code == 401


def test_an_upload_can_carry_on(client, auth_headers, music_dir):
    url = '/api/music/upload?p=A/B/c.lrc&total=6'
    cut = client.put(url + '&off=0', headers=auth_headers, environ_overrides={'CONTENT_LENGTH': '6'}, data=b'abc')
    assert cut.status_code == 400 and not (music_dir / 'A' / 'B' / 'c.lrc').exists()
    have = client.get(url, headers=auth_headers).get_json()
    assert have['existed'] is False and have['have'] == 3
    rest = client.put(url + '&off=3', data=b'def', headers=auth_headers)
    assert rest.get_json() == {'ok': True, 'existed': False}
    assert (music_dir / 'A' / 'B' / 'c.lrc').read_bytes() == b'abcdef'
    assert client.get(url, headers=auth_headers).get_json()['existed'] is True
