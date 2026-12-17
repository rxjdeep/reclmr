from datetime import datetime

from routes import wrapped


def _t(*a):
    return int(datetime(*a).timestamp())


TRACKS = {
    'a': {'t': 'One', 'ar': 'X; Y', 'as': [['x', 'X'], ['y', 'Y']], 'al': 'Alb', 'li': 'al1', 'd': 120, 'g': 'Rap', 'c': 'c1'},
    'b': {'t': 'Two', 'ar': 'Z', 'as': [['z', 'Z']], 'al': '', 'd': 60, 'g': 'Rock', 'c': ''},
}
ROWS = [
    (_t(2025, 12, 30, 10), 'b', 'Two', 'Z', '', 60),
    (_t(2026, 1, 1, 23), 'a', 'One', 'X', 'Alb', 120),
    (_t(2026, 1, 2, 23), 'a', 'One', 'X', 'Alb', 120),
    (_t(2026, 1, 2, 23, 5), 'a', 'One', 'X', 'Alb', 120),
    (_t(2026, 3, 5, 9), 'b', 'Two', 'Z', '', 60),
    (_t(2026, 3, 5, 9, 5), 'gone', None, None, None, None),
]


def test_a_year_is_counted():
    r = wrapped.summarise(ROWS, TRACKS, '2026')
    assert (r['plays'], r['minutes'], r['songs'], r['artists']) == (4, 7, 2, 3)
    assert r['topSongs'][0]['title'] == 'One' and r['topSongs'][0]['plays'] == 3
    assert {a['name'] for a in r['topArtists'][:2]} == {'X', 'Y'}          # every credited artist counts
    assert r['peakHour'] == 23 and r['streak'] == 2 and r['activeDays'] == 3
    assert r['repeat']['plays'] == 2 and r['first']['title'] == 'One'
    assert r['newArtists'] == 2                                            # Z was already heard in 2025
    assert r['periods'][:2] == ['2026', '2025'] and r['periods'][-1] == 'all'


def test_a_month_and_an_empty_period():
    assert wrapped.summarise(ROWS, TRACKS, '2026-03')['plays'] == 1
    assert wrapped.summarise(ROWS, TRACKS, '2024')['plays'] == 0
    assert wrapped.summarise(ROWS, TRACKS, 'all')['newArtists'] is None


def test_the_endpoint(client, auth_headers, monkeypatch):
    monkeypatch.setattr(wrapped, '_plays', lambda: ROWS)
    from routes import music
    monkeypatch.setattr(music, '_library_data', lambda: {'tracks': [dict(v, f=k) for k, v in TRACKS.items()]})
    assert client.get('/api/music/wrapped?period=2026', headers=auth_headers).get_json()['plays'] == 4
    assert client.get('/api/music/wrapped?period=20%27', headers=auth_headers).status_code == 400


def test_needs_a_login(client):
    assert client.get('/api/music/wrapped').status_code == 401


def test_plays_by_day():
    rows = {(r[0], r[1]): r for r in wrapped.daily(ROWS, TRACKS)}
    assert rows[('2026-01-02', 'a')] == ['2026-01-02', 'a', 'One', 'X; Y', 'Alb', 240_000, 2]
    assert rows[('2025-12-30', 'b')][6] == 1
    assert not any(k[1] == 'gone' for k in rows)


def test_plays_endpoint(client, auth_headers, monkeypatch):
    monkeypatch.setattr(wrapped, '_plays', lambda: ROWS)
    from routes import music
    monkeypatch.setattr(music, '_library_data', lambda: {'tracks': [dict(v, f=k) for k, v in TRACKS.items()]})
    assert sum(r[6] for r in client.get('/api/music/plays', headers=auth_headers).get_json()['rows']) == 5


def test_plays_needs_a_login(client):
    assert client.get('/api/music/plays').status_code == 401
