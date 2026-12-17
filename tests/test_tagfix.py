import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location('tagfix_watcher', Path(__file__).resolve().parent.parent / 'scripts' / 'tagfix_watcher.py')
tf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tf)
KEEP = tf.load_keep()


def test_unseparated_artists_are_split():
    s = lambda n: tf.split_artist(n, KEEP)
    assert s('Galantis/Zack Martino') == 'Galantis; Zack Martino'
    assert s('Rain Man/Krysta Youngs/T-Mass') == 'Rain Man; Krysta Youngs; T-Mass'
    assert s('KR$NA, Umair, Mukesh') == 'KR$NA; Umair; Mukesh'
    assert s('Pharrell ft. Daddy Yankee') == 'Pharrell; Daddy Yankee'
    assert s('E-40 featuring The Click') == 'E-40; The Click'
    assert s('DJ Spooky Vs. Dave Lombardo') == 'DJ Spooky; Dave Lombardo'


def test_album_artist_becomes_the_first_artist(monkeypatch):
    import tagtools

    class Song:
        def __init__(self, artist, albumartist):
            self.tags = {'artist': [artist], 'albumartist': [albumartist]}

        def save(self):
            pass

    for before, after in (('A, B', 'A'), ('A; B; C', 'A'), ('A feat. B', 'A'), ('AC/DC', 'AC/DC'), ('Tyler, The Creator', 'Tyler, The Creator'), ('Solo', 'Solo')):
        song = Song(before, before)
        monkeypatch.setattr(tagtools, 'read_tags', lambda p, song=song: song)
        tagtools.fix_file('x.m4a', KEEP, False)
        assert song.tags['albumartist'] == [after], before
        assert song.tags['artist'] == [tagtools.split_artist(before, KEEP) or before], before


def test_single_names_and_already_separated_ones_are_left_alone():
    s = lambda n: tf.split_artist(n, KEEP)
    for n in ('AC/DC', 'Tyler, The Creator', 'Fear, and Loathing in Las Vegas', 'Mac Miller', 'Silent Attack & nuvoices',
              'VISUAL ARTS / Key', 'Dr. Dre; Snoop Dogg', 'C:/18hzr/breakcore', ''):
        assert s(n) is None, n
