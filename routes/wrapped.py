"""Wrapped: what you listened to, from Navidrome's play history (the scrobbles table: one row per play, with its time)."""
import os
import sqlite3
import time
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta

from flask import Blueprint, jsonify, request

bp = Blueprint('wrapped', __name__)


def _db_path():
    return os.environ.get('RECLMR_NAVIDROME_DB') or '/var/lib/navidrome/navidrome.db'


def _plays():
    """[(unix time, song id, title, artist, album, seconds)] for this user, oldest first. Read only."""
    from routes import music
    conf = music._nd_conf()
    if not conf:
        return []
    con = sqlite3.connect('file:%s?mode=ro' % _db_path(), uri=True, timeout=10)
    try:
        return con.execute(
            'SELECT s.submission_time, s.media_file_id, m.title, m.artist, m.album, m.duration FROM scrobbles s '
            'JOIN user u ON u.id = s.user_id LEFT JOIN media_file m ON m.id = s.media_file_id '
            'WHERE u.user_name = ? COLLATE NOCASE ORDER BY s.submission_time', (conf[1],)).fetchall()
    finally:
        con.close()


def _in_period(d, period):
    return period == 'all' or d.strftime('%Y-%m-%d').startswith(period + '-')


def _streak(days):
    best = run = 0
    prev = None
    for d in sorted(days):
        run = run + 1 if prev and d - prev == timedelta(days=1) else 1
        best, prev = max(best, run), d
    return best


def summarise(rows, tracks, period):
    """The numbers for one period ('all', '2026' or '2026-11'). `tracks` is the library by song id."""
    dated = [(datetime.fromtimestamp(r[0]), r) for r in rows]
    months = sorted({d.strftime('%Y-%m') for d, _ in dated}, reverse=True)
    periods = sorted({m[:4] for m in months}, reverse=True) + months + (['all'] if months else [])
    songs, artists, albums, genres = Counter(), Counter(), Counter(), Counter()
    song_info, artist_info, album_info = {}, {}, {}
    hours, by_month, by_day, day_song = [0] * 24, defaultdict(float), Counter(), Counter()
    seconds, first, total = 0.0, None, 0
    heard_before, new_artists = set(), set()
    started = False
    for i, (d, (ts, sid, title, artist, album, dur)) in enumerate(dated):
        t = tracks.get(sid) or {}
        title = t.get('t') or title
        if not title:                                           # a play of a song that is gone from the library and the database
            continue
        credits = [(c[0], c[1]) for c in t.get('as') or []] or [(t.get('ai') or t.get('ar') or artist, t.get('ar') or artist or 'Unknown Artist')]
        # the same song kept twice (a single and the album) counts as one song
        key = ((title or '').lower(), (credits[0][1] or '').lower())
        if not _in_period(d, period):
            if not started:
                heard_before.update(a for a, _ in credits)
            continue
        started = True
        total += 1
        length = float(t.get('d') or dur or 0)
        if i + 1 < len(dated):                                  # skipped part way: no longer than until the next play began (a play counts from 30 s)
            length = min(length, max(30, dated[i + 1][1][0] - ts))
        seconds += length
        cover = t.get('c') or ''
        songs[key] += 1
        song_info[key] = {'id': sid, 'title': title, 'artist': t.get('ar') or artist or '', 'c': cover}
        for aid, name in credits:
            artists[aid] += 1
            artist_info.setdefault(aid, {'id': aid, 'name': name, 'covers': Counter()})['covers'][cover] += 1
            if aid not in heard_before:
                new_artists.add(aid)
        al = t.get('al') or album
        if al:
            ak = t.get('li') or al.lower()
            albums[ak] += 1
            album_info[ak] = {'id': t.get('li') or '', 'name': al, 'artist': t.get('aa') or credits[0][1], 'c': cover}
        if t.get('g'):
            genres[t['g']] += 1
        hours[d.hour] += 1
        by_month[d.strftime('%Y-%m')] += length
        day = d.date()
        by_day[day] += 1
        day_song[(day, key)] += 1
        if first is None:
            first = dict(song_info[key], date=day.isoformat())
    out = {'period': period, 'periods': periods, 'plays': total}
    if not total:
        return out

    def art(aid, n):
        a = artist_info[aid]
        covers = [c for c, _ in a['covers'].most_common() if c]
        return {'id': aid, 'name': a['name'], 'plays': n, 'c': covers[0] if covers else ''}

    peak = max(range(24), key=lambda h: hours[h])
    big_day, big_n = by_day.most_common(1)[0]
    (rep_day, rep_key), rep_n = day_song.most_common(1)[0]
    days = list(by_day)
    out.update({
        'from': min(days).isoformat(), 'to': max(days).isoformat(),
        'minutes': round(seconds / 60), 'songs': len(songs), 'artists': len(artists), 'albums': len(albums),
        'topSongs': [dict(song_info[k], plays=n) for k, n in songs.most_common(50)],
        'topArtists': [art(a, n) for a, n in artists.most_common(5)],
        'topAlbums': [dict(album_info[k], plays=n) for k, n in albums.most_common(5)],
        'topGenres': [{'name': g, 'plays': n} for g, n in genres.most_common(5)],
        'hours': hours, 'peakHour': peak,
        'months': [{'month': m, 'minutes': round(s / 60)} for m, s in sorted(by_month.items())],
        'bigDay': {'date': big_day.isoformat(), 'plays': big_n},
        'repeat': dict(song_info[rep_key], date=rep_day.isoformat(), plays=rep_n),
        'streak': _streak(days), 'activeDays': len(days), 'first': first,
        # only meaningful when there is history from before the period
        'newArtists': len(new_artists) if heard_before else None,
    })
    return out


def daily(rows, tracks):
    """Plays per song per day: [[day, song id, title, artist, album, milliseconds, plays]]."""
    out = {}
    for i, (ts, sid, title, artist, album, dur) in enumerate(rows):
        t = tracks.get(sid) or {}
        title = t.get('t') or title
        if not title:
            continue
        length = float(t.get('d') or dur or 0)
        if i + 1 < len(rows):                                   # skipped part way, as in summarise()
            length = min(length, max(30, rows[i + 1][0] - ts))
        day = datetime.fromtimestamp(ts).date().isoformat()
        row = out.setdefault((day, sid), [day, sid, title, t.get('ar') or artist or '', t.get('al') or album or '', 0, 0])
        row[5] += int(length * 1000)
        row[6] += 1
    return list(out.values())


@bp.route('/api/music/plays')
def plays():
    """The play history by day, for apps that draw their own statistics."""
    from routes import music
    try:
        rows = _plays()
    except sqlite3.Error:
        return jsonify({'error': 'Could not read the play history'}), 503
    tracks = {t['f']: t for t in music._library_data().get('tracks', [])}
    return jsonify({'rows': daily(rows, tracks)})


@bp.route('/api/music/wrapped')
def wrapped():
    from routes import music
    period = request.args.get('period') or str(date.today().year)
    if period != 'all' and not (len(period) in (4, 7) and period[:4].isdigit() and (len(period) == 4 or (period[4] == '-' and period[5:].isdigit()))):
        return jsonify({'error': 'bad period'}), 400
    try:
        rows = _plays()
    except sqlite3.Error:
        return jsonify({'error': 'Could not read the play history'}), 503
    if not rows:
        return jsonify({'error': 'No play history yet. Wrapped needs Navidrome.'}), 404
    tracks = {t['f']: t for t in music._library_data().get('tracks', [])}
    return jsonify(dict(summarise(rows, tracks, period), made=int(time.time())))
