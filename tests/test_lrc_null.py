"""The online lookup's parser must not be shadowed by the parser for .lrc files and edited lyrics."""
from routes import music


def test_online_lyrics_parse_to_a_list_of_lines():
    lines = music._parse_lrc('[00:01.00] hello\n[00:02.50] world')
    assert [x[1] for x in lines] == ['hello', 'world'] and lines[0][0] == 1000
    assert not music._parse_lrc(None)


def test_lrc_files_still_parse():
    assert music._parse_lrc_file('just words')['synced'] is False
