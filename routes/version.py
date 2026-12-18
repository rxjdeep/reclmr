"""Version info route for About panel.

Single source of truth: VERSION below, which must match CHANGELOG[0].
`date` shown in the About panel is the release date of that entry.
"""
import json
from flask import Blueprint, jsonify

bp = Blueprint('version', __name__)

VERSION = "0.25.8"

CHANGELOG = [
    {
        "version": "0.25.8",
        "date": "2026-12-19",
        "changes": [
            "Music: an upload that drops can carry on where it stopped",
            "Same resume as the phone backup",
            "Lyrics files (.lrc) can be uploaded beside a song",
        ]
    },
    {
        "version": "0.25.7",
        "date": "2026-12-18",
        "changes": [
            "Music: upload a song into the music folder at /api/music/upload",
            "Never replaces an existing file, music files only, and only inside the music folder",
            "Navidrome is told to scan afterwards",
        ]
    },
    {
        "version": "0.25.6",
        "date": "2026-12-17",
        "changes": [
            "Music: play history by day at /api/music/plays",
            "Read-only, from Navidrome's scrobbles, for apps that draw their own listening statistics",
        ]
    },
    {
        "version": "0.25.5",
        "date": "2026-12-17",
        "changes": [
            "Tag fixer: album artist is the first artist",
            "New songs with several artists keep them all in the artist tag, but the album artist is set to the first one, so players no longer list a pair of artists as an artist of its own",
        ]
    },
    {
        "version": "0.25.4",
        "date": "2026-12-12",
        "changes": [
            "Online lyrics work again",
            "Fixed a crash in the online lyrics lookup, present since the lyrics editor was added",
            "Songs whose title starts with With, such as With You, now find lyrics",
        ]
    },
    {
        "version": "0.25.3",
        "date": "2026-12-12",
        "changes": [
            "A dropped music drive no longer breaks the library",
            "When the music drive drops off USB the library keeps showing the last good copy with an offline notice, instead of an error",
        ]
    },
    {
        "version": "0.25.2",
        "date": "2026-12-10",
        "changes": [
            "Gallery videos convert on the graphics chip",
            "Live conversion uses the Intel graphics chip through Jellyfin ffmpeg when the app has access, which ends the buffering on 4K HDR",
            "Very heavy videos start in 720p, tap to switch to Original",
        ]
    },
    {
        "version": "0.25.1",
        "date": "2026-12-10",
        "changes": [
            "Lighter video viewer",
            "Outside full screen the buttons are plain icons under the video and stay put",
            "Full screen shows only the video, tap for the seek bar",
            "Removed the big centre button and the floating pills",
        ]
    },
    {
        "version": "0.25.0",
        "date": "2026-12-10",
        "changes": [
            "Gallery videos stream live, no copies",
            "Videos play from the original when the device can, and are converted live while you watch when it cannot",
            "Nothing is stored and nothing is converted in advance",
            "Tap Original or 720p in the player to choose the quality",
        ]
    },
    {
        "version": "0.24.0",
        "date": "2026-12-10",
        "changes": [
            "Gallery videos play properly",
            "Heavy phone videos get a light 720p copy, made in the background, so they play and stream anywhere",
            "New video controls with scrubbing, mute, full screen and double tap to skip 10 seconds",
            "Download, info and delete no longer cover the scrub bar",
        ]
    },
    {
        "version": "0.23.0",
        "date": "2026-12-03",
        "changes": [
            "Show all pages on the phone look like Spotify's Recents",
            "Centred title, picture rows with a detail line and a button for the menu",
            "Recently played and Recently added are grouped by day",
            "Applies to Recently played, Top artists, Recently added and Albums for you",
        ]
    },
    {
        "version": "0.22.9",
        "date": "2026-12-03",
        "changes": [
            "Heavier shadow on About the artist",
            "Wider, darker shadow on the edge with more artists",
        ]
    },
    {
        "version": "0.22.8",
        "date": "2026-12-03",
        "changes": [
            "Wider peek again, with a strong shadow over it",
            "The wider part of the next artist is back, with a strong shadow on that edge",
        ]
    },
    {
        "version": "0.22.7",
        "date": "2026-12-03",
        "changes": [
            "Narrower peek of the next artist",
            "About half as much of the next artist shows",
        ]
    },
    {
        "version": "0.22.6",
        "date": "2026-12-03",
        "changes": [
            "About the artist shows part of the next artist",
            "Part of the next artist is visible inside the card instead of a shadow",
        ]
    },
    {
        "version": "0.22.5",
        "date": "2026-12-03",
        "changes": [
            "Edge shadow instead of arrows on About the artist",
            "A shadow on the side of the picture where there are more artists",
        ]
    },
    {
        "version": "0.22.4",
        "date": "2026-12-03",
        "changes": [
            "Stop tracking a temporary file",
            "A temporary music index no longer ships with the repository",
        ]
    },
    {
        "version": "0.22.3",
        "date": "2026-12-03",
        "changes": [
            "Arrows on About the artist show there are more artists",
            "An arrow on the picture when there is another artist",
            "tap it or swipe",
        ]
    },
    {
        "version": "0.22.2",
        "date": "2026-12-03",
        "changes": [
            "One About the artist card, artists swiped inside it",
            "A single card with a 1 / 3 counter",
            "the artists slide within it",
        ]
    },
    {
        "version": "0.22.1",
        "date": "2026-12-03",
        "changes": [
            "About the artist swipes through all the artists",
            "The row of round pictures is gone",
            "About the artist is now one card per credited artist, swiped sideways",
        ]
    },
    {
        "version": "0.22.0",
        "date": "2026-12-03",
        "changes": [
            "Now Playing: lyrics card and a sideways row of artists",
            "The single lyric line under the cover is gone",
            "A lyrics card above About the artist follows the song and opens the full lyrics page",
            "Credits are now a row of artists you scroll sideways",
        ]
    },
    {
        "version": "0.21.0",
        "date": "2026-12-03",
        "changes": [
            "Music in Wrapped",
            "Every story in Wrapped plays one of your songs, with a mute button",
            "Your own music pauses while it is open and carries on after",
            "These snippets are not counted as plays",
        ]
    },
    {
        "version": "0.20.1",
        "date": "2026-12-03",
        "changes": [
            "Stop tracking runtime files",
            "The saved library copy and the saved loops are no longer part of the repository",
        ]
    },
    {
        "version": "0.20.0",
        "date": "2026-12-03",
        "changes": [
            "Your Wrapped: your listening as a full-screen story",
            "Minutes, top songs artists albums and genres, peak hour, on-repeat, streaks and month chart, from Navidrome play history",
            "Pick a month, the year or all time",
            "Play or save your top songs as a playlist, and save the summary as a picture",
            "Open it from the Home banner or the settings menu",
        ]
    },
    {
        "version": "0.19.3",
        "date": "2026-11-29",
        "changes": [
            "Scrolling the lyrics no longer triggers pull to refresh",
            "The lyrics page ignores the pull-down refresh gesture and keeps the pull inside the lyrics",
        ]
    },
    {
        "version": "0.19.2",
        "date": "2026-11-29",
        "changes": [
            "Tap the lyric line in Now Playing to open the lyrics page",
            "On a phone, tapping the live lyric line under the cover opens the full lyrics page",
        ]
    },
    {
        "version": "0.19.1",
        "date": "2026-11-29",
        "changes": [
            "Volume slider for this phone in Connect to a device",
            "On a phone the Connect to a device sheet now has a This phone volume slider in the same style as the laptop one",
        ]
    },
    {
        "version": "0.19.0",
        "date": "2026-11-26",
        "changes": [
            "Desktop search dropdown like Spotify",
            "Typing in the desktop Spotify search box shows a dropdown: suggestions, then songs, artists and albums with pictures",
            "Arrow keys move, Enter opens the full results, Esc closes, X clears",
            "Empty box lists recent searches",
        ]
    },
    {
        "version": "0.18.3",
        "date": "2026-11-26",
        "changes": [
            "Remove Home and Search from the desktop sidebar",
            "The desktop Spotify themes no longer show Home and Search above Your Library (the top bar still has both)",
        ]
    },
    {
        "version": "0.18.2",
        "date": "2026-11-26",
        "changes": [
            "Playlist editing on desktop works like on the phone",
            "The pencil button now shows on desktop too: grips to drag, red buttons to remove, Done to save",
            "The desktop-only row dragging is gone",
        ]
    },
    {
        "version": "0.18.1",
        "date": "2026-11-26",
        "changes": [
            "Fix dragging songs to reorder a playlist on desktop",
            "Drag to reorder in a playlist did nothing with a mouse: the drag ignored mouse movement. Fixed",
        ]
    },
    {
        "version": "0.18.0",
        "date": "2026-11-26",
        "changes": [
            "Swipe the player sideways for next/previous; A–B moved into the seek row",
            "Now Playing: swipe the cover or the title left for the next song and right for the previous one",
            "The A–B loop is a small pill in the middle of the time row on a phone and beside the time on a desktop, so the row of controls stays evenly spaced",
        ]
    },
    {
        "version": "0.17.0",
        "date": "2026-11-26",
        "changes": [
            "Delete a song's file permanently; streaming quality now survives a restart",
            "Song menu (long-press or right-click) has Delete file permanently: asks first, removes the file and its .lrc from the drive",
            "Streaming quality (and the lyrics switch) were thrown away at every start because they had no default: they are kept now",
        ]
    },
    {
        "version": "0.16.1",
        "date": "2026-11-26",
        "changes": [
            "Now Playing artist card: Read more for the biography",
            "The biography is cut to three lines with a Read more / Show less link (tapping the text does the same)",
            "the artist name opens the artist page",
        ]
    },
    {
        "version": "0.16.0",
        "date": "2026-11-26",
        "changes": [
            "Swipe the mini player down to end all playback",
            "Pulling the bar down on a phone stops playback, deletes the session and removes the bar until something plays again",
            "from a device that only controls another one it ends playback there too",
            "other devices that mirror it empty their bar",
        ]
    },
    {
        "version": "0.15.0",
        "date": "2026-11-26",
        "changes": [
            "Library health: check the tags and fix what can be fixed",
            "Settings menu has Library health",
            "it lists artists that are not separated, albums split in pieces (FLAC without a release date), songs with no album and possible duplicates",
            "Fix buttons rewrite the tags and log every change to tagfix.log",
        ]
    },
    {
        "version": "0.14.0",
        "date": "2026-11-26",
        "changes": [
            "Lyrics editor: fix the words or the timing of a song's lyrics",
            "Edit lyrics in the song menu and on the lyrics page",
            "Stamp line puts the current time on a line (Ctrl+Enter), shift all lines by a quarter or a second",
            "edits are kept on the server and win over the files and LRCLIB",
            "Back to original removes the edit",
        ]
    },
    {
        "version": "0.13.0",
        "date": "2026-11-26",
        "changes": [
            "Saved loops: name a loop and bring it back later",
            "Right-click or hold the A–B button for the loops of this song",
            "a Save button appears when a loop starts",
            "loops are kept on the server so every device has them",
        ]
    },
    {
        "version": "0.12.0",
        "date": "2026-11-26",
        "changes": [
            "Drive offline guard: the library stays when the music drive drops",
            "A monitor checks the music folder every 15 seconds",
            "while it is away the last complete library is shown with a notice",
            "when it returns Navidrome is told to rescan so songs come back by themselves",
        ]
    },
    {
        "version": "0.11.1",
        "date": "2026-11-26",
        "changes": [
            "Tag fixer: new files are found by name, not modification time; can fix named files",
            "A copy of the library gives every file the same modification time, so the watcher now remembers which files it has seen",
            "pass file names to fix just those",
        ]
    },
    {
        "version": "0.11.0",
        "date": "2026-11-26",
        "changes": [
            "Tag fixer: a watcher that separates the artists in new songs",
            "scripts/tagfix_watcher.py rewrites A/B, A, B, feat. and vs. artist tags to A",
            "B on new files",
            "every change is logged so it can be undone",
            "keep-list for names like AC/DC",
        ]
    },
    {
        "version": "0.10.1",
        "date": "2026-11-24",
        "changes": [
            "A–B loop is part of the session: set or clear it from any device",
            "Any device can set the loop",
            "the playing device repeats it and every device shows it",
        ]
    },
    {
        "version": "0.10.0",
        "date": "2026-11-24",
        "changes": [
            "A–B loop: repeat a part of a song (press L at the start and the end, like mpv)",
            "A–B button next to repeat and the L key",
            "the looped part shows on the seek bar",
        ]
    },
    {
        "version": "0.9.4",
        "date": "2026-11-20",
        "changes": [
            "Ask: a song takes its tags from its main artist, not its features",
            "Featured artists no longer make a song match their language or genre",
        ]
    },
    {
        "version": "0.9.3",
        "date": "2026-11-18",
        "changes": [
            "Ask: every language is always offered, however few artists have it",
            "Languages are no longer cut off by the tag limit",
        ]
    },
    {
        "version": "0.9.2",
        "date": "2026-11-18",
        "changes": [
            "Ask: artist languages from Wikidata and MusicBrainz release languages",
            "Two more passes tag every artist with the languages they sing in",
            "A language is searchable even when only one artist has it",
        ]
    },
    {
        "version": "0.9.1",
        "date": "2026-11-15",
        "changes": [
            "Artist tagging for Ask starts by itself after the server boots",
            "Resumes after a restart until every artist is tagged",
        ]
    },
    {
        "version": "0.9.0",
        "date": "2026-11-15",
        "changes": [
            "Ask your library in plain words: “show me all the punjabi songs i've got”",
            "Search page: ✨ Ask AI (or Enter on a sentence) lists the matching songs with Play and Shuffle",
            "Artists are tagged from MusicBrainz in the background (genres, country), songs also by the script of their title",
            "A small local model (Ollama, qwen2.5:3b) handles questions with not/years/liked/most played",
            "plain ones are answered from the tags at once",
        ]
    },
    {
        "version": "0.8.50",
        "date": "2026-11-14",
        "changes": [
            "Removing the last song ends playback for good",
            "The server forgets the session, so no device brings the old queue back",
        ]
    },
    {
        "version": "0.8.49",
        "date": "2026-11-14",
        "changes": [
            "The playing song can be removed from the queue too",
            "× on the playing row skips to the next song",
            "Removing the last song stops playback",
        ]
    },
    {
        "version": "0.8.48",
        "date": "2026-11-14",
        "changes": [
            "Report how the queue side panel looks, to find why a button does not show",
            "One diagnostic line per page load when the queue side panel opens",
        ]
    },
    {
        "version": "0.8.47",
        "date": "2026-11-14",
        "changes": [
            "Remove button in the narrow-window queue sheet too",
            "× on queue sheet rows (windows narrower than 760 px)",
        ]
    },
    {
        "version": "0.8.46",
        "date": "2026-11-14",
        "changes": [
            "Queue remove buttons are always visible (dim until hovered)",
            "× no longer hides until hover",
        ]
    },
    {
        "version": "0.8.45",
        "date": "2026-11-14",
        "changes": [
            "Remove button on the desktop queue side panel",
            "The × now also shows on the Spotify-theme queue panel beside the page",
        ]
    },
    {
        "version": "0.8.44",
        "date": "2026-11-14",
        "changes": [
            "Desktop queue rows have a remove button",
            "Hover a queue row (full player and Spotify theme queue page) to remove it with ×",
        ]
    },
    {
        "version": "0.8.43",
        "date": "2026-11-12",
        "changes": [
            "A device that only mirrored another one now loads the right song when it takes over",
            "Takeover compares with the song the audio element has loaded, not the one on screen",
            "Play button loads the shown song if another one is loaded",
        ]
    },
    {
        "version": "0.8.42",
        "date": "2026-11-12",
        "changes": [
            "High-resolution files (above 48 kHz) are served as a 48 kHz copy, so phones don't play them in slow motion",
            "96/192 kHz songs are converted once to a 48 kHz 16-bit FLAC and cached",
        ]
    },
    {
        "version": "0.8.41",
        "date": "2026-11-12",
        "changes": [
            "A takeover's echo no longer restarts the song on the new device",
            "After a takeover the device ignores the follow-up state for 8 s",
            "A silent device with the right song just resumes, without seeking",
        ]
    },
    {
        "version": "0.8.40",
        "date": "2026-11-12",
        "changes": [
            "Log device switches in detail (reports, song changes, takeover result)",
            "Server journal records song changes, ignored and stale reports",
            "A device logs whether it applied a takeover",
        ]
    },
    {
        "version": "0.8.39",
        "date": "2026-11-12",
        "changes": [
            "Rapid seeking no longer queues requests or triggers a restart from 0:00",
            "Seeks are coalesced: only the last one reaches the audio element",
            "The stall watchdog waits for a seek to load (12 s) and counts arriving data as progress, instead of reloading the song",
        ]
    },
    {
        "version": "0.8.38",
        "date": "2026-11-12",
        "changes": [
            "Seek bar shows how much is loaded, and pulses while the player waits for data",
            "Seek bars (full player and phone sheet) draw a lighter stretch for the buffered range",
            "The bar pulses while loading or seeking",
        ]
    },
    {
        "version": "0.8.37",
        "date": "2026-11-12",
        "changes": [
            "Device switching: a device told it is the active one now catches up to the server's song and plays, even if the switch message never reached it",
            "connect: missed takeover is recovered on reconnect",
            "connect: active device syncs to the newer server session",
        ]
    },
    {
        "version": "0.8.36",
        "date": "2026-11-12",
        "changes": [
            "Switching devices: the session now stores the exact current song and a device taking over plays that id; connects and transfers are logged with the app version",
            "connect: session stores the current song id",
            "connect: takeover uses the id, not a queue index",
            "connect: hello/transfer lines in the journal with app version",
        ]
    },
    {
        "version": "0.8.35",
        "date": "2026-11-11",
        "changes": [
            "Volume slider: a vibration on every notch and visible notches (every 2, taller every 10) that light up",
            "volume: haptic tick on each step",
            "volume: notches under the slider",
        ]
    },
    {
        "version": "0.8.34",
        "date": "2026-11-11",
        "changes": [
            "Laptop volume is a slider that moves in even numbers (0 to 100, steps of 2)",
            "volume: slider replaces the two buttons",
            "volume: /api/volume/set accepts even numbers only",
            "volume agent: sets an exact level",
        ]
    },
    {
        "version": "0.8.33",
        "date": "2026-11-11",
        "changes": [
            "Stalls and slow refresh: page load retries a hung connection after 4s, first stall retry at 3s, player reports stalls to the server log, cover requests limited so they cannot starve a song",
            "sw: bounded page load with fresh retries",
            "player: first retry for a song that never starts at 3s",
            "player: stalls and slow starts reported to the server journal",
            "server: at most 6 cover requests at once",
        ]
    },
    {
        "version": "0.8.32",
        "date": "2026-11-11",
        "changes": [
            "Artist page: a song filed under an artist's own folder counts as theirs, even in a collab",
            "artist: collabs filed under the artist's folder count as their own",
        ]
    },
    {
        "version": "0.8.31",
        "date": "2026-11-11",
        "changes": [
            "Artist page: their own songs and releases first; albums they only guest on go under Appears on",
            "artist: own songs first in Popular",
            "artist: Discography only lists their releases",
            "artist: Appears on section for guest spots",
        ]
    },
    {
        "version": "0.8.30",
        "date": "2026-11-11",
        "changes": [
            "Laptop volume buttons: a small agent on the laptop (macOS and Linux) lets the phone's Connect menu turn its volume up or down",
            "new: routes/volume.py",
            "new: scripts/volume_agent.py",
            "player: volume row in Connect menu",
            "docs: laptop-volume.md",
        ]
    },
    {
        "version": "0.8.29",
        "date": "2026-11-11",
        "changes": [
            "Player: one shared song across all devices; the server session is the truth, idle devices follow it",
            "player: devices follow the shared session",
            "player: restore from server first",
        ]
    },
    {
        "version": "0.8.28",
        "date": "2026-11-11",
        "changes": [
            "Connect: switching playback to another device moves the song this device is showing",
            "connect: transfer carries the sender's song",
        ]
    },
    {
        "version": "0.8.27",
        "date": "2026-11-11",
        "changes": [
            "Player: a device resumes its own last song on open; another device's session is only adopted when this one has nothing saved",
            "player: own state wins on restore",
            "player: no silent takeover of idle session",
        ]
    },
    {
        "version": "0.8.26",
        "date": "2026-11-10",
        "changes": [
            "Library: Recents now sorts playlists by last change; Playlists filter is the default",
            "library: playlist recents sort",
            "library: default filter playlists",
        ]
    },
    {
        "version": "0.8.25",
        "date": "2026-11-09",
        "changes": [
            "No saved copy of the page: every start loads fresh from the server, update check runs immediately",
            "sw: navigation network-only",
            "core: immediate check",
        ]
    },
    {
        "version": "0.8.24",
        "date": "2026-11-08",
        "changes": [
            "Fix reload loop at the root: the saved page copy now refreshes, one reload at most",
            "The service worker's saved copy of the page never refreshed (reading it failed with Response body is already used), so opening the app showed an old page until a new version cleared it",
            "now it refreshes",
            "An update waiting means one reload right after opening and none on later opens (a second signal from the service worker no longer causes a second reload)",
        ]
    },
    {
        "version": "0.8.23",
        "date": "2026-11-08",
        "changes": [
            "Fix: the app no longer reloads repeatedly on start",
            "The update check cleared nothing, so the saved copy of the page kept the old version and the app reloaded every few seconds",
            "it now clears that copy first and tries each new version only once",
        ]
    },
    {
        "version": "0.8.22",
        "date": "2026-11-08",
        "changes": [
            "Streaming quality: 160 kbps option",
            "Added 160 kbps (between 128 and 192) to the Wi-Fi and Mobile quality sliders",
        ]
    },
    {
        "version": "0.8.21",
        "date": "2026-11-08",
        "changes": [
            "Playback: stall recovery within about 2 seconds mid-song",
            "When sound stops mid-song the player resets and reloads it after about 2 seconds instead of 8 (the longer wait stays at the very start of a song, which may still be converting)",
        ]
    },
    {
        "version": "0.8.20",
        "date": "2026-11-08",
        "changes": [
            "Playback: background prep can't block a song, and a stall retry is a full reset",
            "The background get-the-next-songs-ready jobs now use at most one of the two conversion slots, skip repeats and never queue more than two, so a song you press play on is not stuck behind them",
            "When playback stalls, the retry now fully resets the audio element and sends a new request, like closing and reopening the app",
        ]
    },
    {
        "version": "0.8.19",
        "date": "2026-11-08",
        "changes": [
            "App update pill: tap to reload when an update is waiting behind playing music",
            "When a newer version is available but music is playing or a playlist edit is open, an Update ready pill appears (tap to reload)",
            "the page reloads by itself as soon as playback pauses",
            "Checks for updates every 2 minutes and a few seconds after opening",
        ]
    },
    {
        "version": "0.8.18",
        "date": "2026-11-08",
        "changes": [
            "Playlist reorder: normal scroll speed with the second finger; diagnostics removed",
            "The second finger now scrolls the list at normal finger speed",
            "Removed the temporary touch diagnostics",
        ]
    },
    {
        "version": "0.8.17",
        "date": "2026-11-08",
        "changes": [
            "Temporary touch diagnostics for the two-finger playlist drag",
            "Temporary: records the raw touch sequence of a drag-handle press on a phone to /tmp so the two-finger reorder can be fixed from real data (to be removed)",
        ]
    },
    {
        "version": "0.8.16",
        "date": "2026-11-08",
        "changes": [
            "Playlist reorder: the held row follows only the finger holding it",
            "A touch drag is now driven only by the held finger's own touch, so a second finger (or Android's mixed-up pointer events) can't take the row over",
        ]
    },
    {
        "version": "0.8.15",
        "date": "2026-11-08",
        "changes": [
            "Playlist reorder: held row survives the second finger touching down",
            "Android could cancel the held finger's pointer events when a second finger landed, ending the drag and turning the second finger into a tap that selected a track",
            "the held finger is now also followed by touch events until it lifts",
        ]
    },
    {
        "version": "0.8.14",
        "date": "2026-11-08",
        "changes": [
            "Playlist reorder: the second finger no longer selects a track",
            "While a row is held, taps are ignored, and for half a second after the helper finger lifts, so scrolling with the second finger can't select the track under it",
        ]
    },
    {
        "version": "0.8.13",
        "date": "2026-11-08",
        "changes": [
            "App reloads itself when a newer version is available",
            "When the page returns to the foreground (and every 5 minutes) it checks for a newer version and reloads, unless music is playing or a playlist edit is open",
            "The Android app no longer keeps showing an old version until force-stopped",
        ]
    },
    {
        "version": "0.8.12",
        "date": "2026-11-08",
        "changes": [
            "Playlist reorder: second finger via touch events",
            "The helper finger that scrolls the list while a row is held is now tracked with touch events, so it works wherever it lands and never scrolls the page",
        ]
    },
    {
        "version": "0.8.11",
        "date": "2026-11-08",
        "changes": [
            "Playlist reorder: scroll with a second finger",
            "While holding a row's handle in playlist edit mode, a second finger swipes the list up or down to move quickly (the held row stays under the first finger)",
        ]
    },
    {
        "version": "0.8.10",
        "date": "2026-11-07",
        "changes": [
            "Lyrics added later show up without waiting",
            "A song with no lyrics is no longer remembered as having none (server memory or player), so a .lrc added afterwards appears straight away",
        ]
    },
    {
        "version": "0.8.9",
        "date": "2026-11-07",
        "changes": [
            "Now Playing swipe-down really stops the content scrolling",
            "The pull-down can now cancel the browser's scroll before it starts (it was passive, and a scroll already begun cannot be stopped), so turning back up mid-pull no longer scrolls the cards",
        ]
    },
    {
        "version": "0.8.8",
        "date": "2026-11-07",
        "changes": [
            "Now Playing swipe-down no longer scrolls the content",
            "Pulling Now Playing down locks its content scroll for the whole drag, so turning the finger back up no longer scrolls the cards",
        ]
    },
    {
        "version": "0.8.7",
        "date": "2026-11-07",
        "changes": [
            "Search and Genres see every genre tag",
            "Songs keep all their genre tags (Navidrome genres list), not just the first",
            "Search matches any of them and each genre lists its songs",
        ]
    },
    {
        "version": "0.8.6",
        "date": "2026-11-07",
        "changes": [
            "music search: genre results and search history",
            "Searching matches genres: a Genres chip and shelf open that genre",
            "Search keeps your last 12 searches (Enter or opening a result), shown on the Search page, with remove and clear",
        ]
    },
    {
        "version": "0.8.5",
        "date": "2026-11-06",
        "changes": [
            "music home: Recently added shows songs, not albums",
            "The Recently added shelf on the music home screen lists individual songs, newest first",
            "Its Show all link opens the full Recently Added song list",
        ]
    },
    {
        "version": "0.8.4",
        "date": "2026-11-05",
        "changes": [
            "With Navidrome, songs now play straight from the file on disk",
            "Navidrome stays the library backend (tags, playlists, stars, covers)",
            "the audio no longer passes through it",
            "The file is found by the exact size Navidrome reports (its own path is made up on some setups), so no settings are needed",
            "Quality conversions and quick-start copies also come from the local file, reusing copies already made",
            "A song whose file is not on this machine still plays through Navidrome as before",
            "X-Reclmr-Via: file or navidrome on a stream response shows which path a song took",
        ]
    },
    {
        "version": "0.8.3",
        "date": "2026-11-05",
        "changes": [
            "Simple install: one command, no media server, and the installer no longer stops early",
            "README: clone, run ./install.sh, open localhost:8899",
            "The installer asks where your music is",
            "voice models (~230 MB) are now optional",
            "./install.sh --no-service sets up without starting anything",
            "--yes asks nothing",
            "Fixed: without Tailscale the installer exited before printing the passcode and address",
            "Shorter finish: address, passcode and music folder instead of a page of tunnel instructions",
            "Docs: Music section (files by default, Navidrome optional)",
        ]
    },
    {
        "version": "0.8.2",
        "date": "2026-11-05",
        "changes": [
            "First open of a big music folder no longer waits for the scan",
            "The library appears at once (titles from file names) while a background thread reads the tags and fills them in",
            "A small notice shows how many songs are left",
            "The saved copy of the library now also speeds up the next open without Navidrome",
        ]
    },
    {
        "version": "0.8.1",
        "date": "2026-11-05",
        "changes": [
            "Quality setting, quick-start copies, lyrics files and Opus work without Navidrome",
            "Lower-quality MP3 copies are made with ffmpeg straight from the file, kept, and seekable",
            "Slow-to-start m4a/opus files get a quick-starting copy from the file itself",
            "A .lrc file next to a song gives synced lyrics",
            "Opus files are part of the library",
            "Lyrics worked only for songs in the top folder",
            "now every song",
        ]
    },
    {
        "version": "0.8.0",
        "date": "2026-11-05",
        "changes": [
            "Playlists now work without Navidrome",
            "Playlists are plain .m3u8 files in playlists/ (any other player can open them, a file dropped in shows up)",
            "Create, rename, delete, add, remove, reorder and playlist pictures all work from the music folder alone",
            "The 'Showing tags read from the files' notice is gone: reading the files is the normal way now",
        ]
    },
    {
        "version": "0.7.31",
        "date": "2026-11-04",
        "changes": [
            "Playback recovers by itself when a song stalls",
            "A song whose position stops moving for 6 s reloads from where it was",
            "a second failure asks for the converted copy",
            "a third says so",
            "What the player saw (waiting, stalled, error, cut-short ends) is kept for diagnosis: copy(localStorage.mzDiag)",
        ]
    },
    {
        "version": "0.7.30",
        "date": "2026-11-04",
        "changes": [
            "Fewer stalls: stop the endless background polling, time-limit slow requests",
            "Home-screen stat chips only poll while the home screen is showing, one request at a time, 8 s limit",
            "The pairing-request poll pauses in hidden tabs and gives up after 8 s",
            "/api/system answer is reused for 2 s (it ran several programs per call)",
            "Service worker serves a saved copy when the network has not answered in 8 s",
            "Requests slower than 2 s are logged to the journal as [slow] with how many were in flight",
            "Cache-bust counter only moves when a cached file changed",
        ]
    },
    {
        "version": "0.7.29",
        "date": "2026-11-04",
        "changes": [
            "Queue rows now swipe right to remove, like the other swipes",
            "Red Remove label moved to the left edge",
        ]
    },
    {
        "version": "0.7.28",
        "date": "2026-11-04",
        "changes": [
            "Swiping a song out of the queue works on the phone again",
            "A blanket touch-action rule was letting the browser take the sideways drag",
            "the queue rows now keep it",
        ]
    },
    {
        "version": "0.7.27",
        "date": "2026-11-04",
        "changes": [
            "Fix the causes of the music/gallery drop-outs found in review",
            "Full session table drops the least recently used session, not the oldest",
            "The page fetches its CSRF token itself in a fresh tab, so first POSTs are no longer refused (403)",
            "A lost session shows the passcode screen instead of a silent player",
            "Script-load retries are capped across all files, with a Reset link on the recovery screen",
            "Quality badge reads what the server really sent (X-Reclmr-Served)",
            "Queue panel: 60 rows with Show more, follows resizes, and floats over the page on narrow windows",
            "Spotify Modern skin uses colour tokens",
            "App usage log is capped, validated and written atomically",
            "bump_version.py moves the cache-bust numbers",
            "scripts/e2e_smoke.py browser smoke test",
        ]
    },
    {
        "version": "0.7.26",
        "date": "2026-11-03",
        "changes": [
            "Session table no longer evicts real sessions",
            "Raise session cap from 50 to 500 so logins (and test logins) stop kicking you out",
        ]
    },
    {
        "version": "0.7.25",
        "date": "2026-11-02",
        "changes": [
            "Spotify Modern theme for the desktop player",
            "New theme: Spotify Modern (profile menu > Theme), the newer Spotify web look: rounded floating panels, a dark search pill, a floating player card and a white play button",
            "Spotify Classic is still there and unchanged",
            "the choice is remembered",
            "Playlist rows, the queue panel and the quality badge work the same in both",
        ]
    },
    {
        "version": "0.7.24",
        "date": "2026-11-02",
        "changes": [
            "Desktop music: a queue panel you can show and hide, and the quality badge in the player bar",
            "The queue button in the desktop player bar now opens a queue panel beside the page (press Q too) instead of taking you to a separate page",
            "The panel stays open while you browse, follows the song and any change to the queue, and jumps to a song when you click it",
            "The player bar shows what is playing (FLAC Lossless, MP3 kbps, or the converted rate), like the phone player",
            "click it to change streaming quality",
        ]
    },
    {
        "version": "0.7.23",
        "date": "2026-11-02",
        "changes": [
            "Fix the endless reload loop (only the logo showing) when a script fails to load",
            "A script that failed to load made the page reload again and again, because the saved mark was wiped before it could be checked",
            "now it retries once a minute, then shows the recovery screen",
            "The first script now loads from the saved copy like the rest",
        ]
    },
    {
        "version": "0.7.22",
        "date": "2026-10-31",
        "changes": [
            "Files: a proper file manager (new folder, rename, copy/cut/paste, drag to move, details pane)",
            "New folder, rename in place (F2), cut / copy / paste (Ctrl+X/C/V) and drag-and-drop to move or Ctrl-drag to copy",
            "Command bar that follows the selection, a details pane with previews, a storage meter and an editable path bar (Ctrl+L)",
            "Rubber-band selection, resizable columns, type-to-jump, Shift/Ctrl multi-select and full keyboard control",
            "Phone: long-press to pick several files with checkmarks, a Places drawer, and a two-line list that adapts to any width",
            "Colour-coded file types with a two-tone folder icon",
            "Fixed the Up button and Backspace (a variable was shadowing the function) and permanent delete from Trash never reporting success",
        ]
    },
    {
        "version": "0.7.21",
        "date": "2026-10-31",
        "changes": [
            "Spotify playlist links: playlists made by people work",
            "Spotify keeps the pictures of playlists made by people on a second image host, which was refused as unexpected",
            "both hosts are accepted now (for playlist and artist links), any other host still is not",
        ]
    },
    {
        "version": "0.7.20",
        "date": "2026-10-31",
        "changes": [
            "Your own picture for a playlist",
            "Playlist menu (right-click, long-press or the three dots) has Change cover",
            "Upload a photo from your device, or paste a Spotify playlist link to use the picture Spotify shows for it",
            "Remove this cover goes back to the mosaic",
            "The picture is cut to a square from the middle and used everywhere the playlist shows, including the page colour",
            "Deleting a playlist removes its picture",
        ]
    },
    {
        "version": "0.7.19",
        "date": "2026-10-31",
        "changes": [
            "Use the browser's own two-finger back/forward swipe",
            "Removed the home-made swipe handler and its arrow",
            "The page no longer switches off the browser's sideways overscroll, so Chrome and Brave's own two-finger swipe goes back and forward, as on YouTube",
            "Pull-to-refresh and up/down rubber-banding stay off",
        ]
    },
    {
        "version": "0.7.18",
        "date": "2026-10-31",
        "changes": [
            "Touchpad swipe always shows its arrow",
            "A sideways swipe now always shows the arrow, in grey when there is no earlier screen to go back to, so it no longer looks dead at the start of the app",
        ]
    },
    {
        "version": "0.7.17",
        "date": "2026-10-31",
        "changes": [
            "Touchpad swipe now works with a real, slightly wobbly finger",
            "The back/forward swipe adds up the whole movement instead of deciding from the first few events, so a bit of up-and-down drift no longer cancels it",
            "Touchpads that report movement in lines work too",
            "A swipe over something that can still scroll sideways scrolls it",
        ]
    },
    {
        "version": "0.7.16",
        "date": "2026-10-31",
        "changes": [
            "Desktop: right-click menu on playlists, touchpad swipe and scroll",
            "Right-clicking a playlist (in the sidebar, on its page header, or on a card) opens a small menu at the pointer: Play, Shuffle play, Play next, Add to queue, Rename, Delete",
            "Arrow keys and Escape work in that menu",
            "A two-finger swipe sideways on a touchpad goes back or forward in any part of the app, with an arrow that follows the swipe",
            "Scrolling with two fingers over the volume bar changes the volume",
        ]
    },
    {
        "version": "0.7.15",
        "date": "2026-10-31",
        "changes": [
            "Skipping songs: one simpler, safer path",
            "One shared way to make and keep a converted song, instead of two copies of the same code",
            "A long file (an audiobook) is no longer copied before it plays",
            "The look-ahead check reads at most 1 MB even if the server ignores the range",
            "Quick skips get the neighbours of the song they end on, not of every song passed",
            "Covers kept ahead are dropped in order and never leak",
        ]
    },
    {
        "version": "0.7.14",
        "date": "2026-10-30",
        "changes": [
            "A short README",
            "README: 64 lines instead of 233 (what it is, how to run it, what is inside, a few screenshots)",
            "the details moved to docs/SETUP.md and docs/ANDROID.md",
        ]
    },
    {
        "version": "0.7.13",
        "date": "2026-10-30",
        "changes": [
            "Skipping songs is fast",
            "Skipping: the covers and the first stretch of the next songs are fetched ahead, so a skip shows the cover and starts the song at once (about 0.6 s instead of 5 s on a slow connection)",
            "Songs whose file made the browser wait (an index at the end, or a cover picture inside, common in m4a and opus files) get an audio-only copy made once and kept, made ahead for the next songs",
            "The next two songs are converted ahead, in every quality",
        ]
    },
    {
        "version": "0.7.12",
        "date": "2026-10-28",
        "changes": [
            "Lyrics: tell versions of a song apart by listening",
            "Lyrics: when the lyrics site has several different versions of a song with the same length (an alternate take, a mislabelled upload), the first seconds of the song are listened to with the server's speech model and the set of lyrics that fits is used, once per song",
            "Saved lyrics are looked up again",
        ]
    },
    {
        "version": "0.7.11",
        "date": "2026-10-28",
        "changes": [
            "Lyrics must match the song",
            "Lyrics: a search hit from LRCLIB is used only if its title and artist match the song playing (it used to take the closest length, so a different song of about the same length could win)",
            "saved lyrics are looked up again",
            "Fixed a Python warning from an old changelog line",
        ]
    },
    {
        "version": "0.7.10",
        "date": "2026-10-28",
        "changes": [
            "No stop in the middle of the swipe down",
            "Now Playing: swiping it away no longer restarts the slide a moment after you let go (the history step did), which was the stop in the middle of the animation",
            "Android app: vibrations no longer make the page wait for the system, which stalled the swipe at the buzz",
        ]
    },
    {
        "version": "0.7.9",
        "date": "2026-10-28",
        "changes": [
            "Smoother Now Playing swipe",
            "Now Playing: the sheet is positioned once per frame, no longer rebuilds its content or the page behind it when it opens or closes, and no longer blocks the browser while you drag it",
            "You can grab it while it is still sliding: it stops under your finger and the direction you were going decides where it settles",
        ]
    },
    {
        "version": "0.7.8",
        "date": "2026-10-28",
        "changes": [
            "Songs change with the screen off",
            "Android app: the CPU and Wi-Fi locks are kept through the gap between songs (they were released the moment a song ended, so a sleeping phone only started the next song when you woke it)",
            "The app is exempted from Doze when installed",
        ]
    },
    {
        "version": "0.7.7",
        "date": "2026-10-27",
        "changes": [
            "Sign-in comes before the walkthrough; clearer passcode wording",
            "Sign-in: the first-run walkthrough now waits until you are signed in, so the name you enter is saved",
            "Login: it says passcode (not password) and tells you where to find it",
        ]
    },
    {
        "version": "0.7.6",
        "date": "2026-10-27",
        "changes": [
            "Your name in the home prompt; tests no longer touch settings.json",
            "Setup asks what to call you, and the home prompt reads yourname@reclmr:~$ (change it in Settings, You)",
            "Tests: the suite now uses its own settings file instead of the real settings.json",
        ]
    },
    {
        "version": "0.7.5",
        "date": "2026-10-27",
        "changes": [
            "Terminal-style home title",
            "Home: the title is a minimal terminal prompt (reclmr@<this machine>:~$ with a blinking cursor), centred at the top",
        ]
    },
    {
        "version": "0.7.4",
        "date": "2026-10-27",
        "changes": [
            "Heavier Halo-style home title",
            "Home: the title is drawn as heavy, wide, cut-corner letters with an orange glowing A under the ring arc (drawn for the app",
            "no font file needed)",
        ]
    },
    {
        "version": "0.7.3",
        "date": "2026-10-27",
        "changes": [
            "Home title in Michroma",
            "Home: the title is set in Michroma, a wide squared face close to the Halo lettering (SIL Open Font License, listed in THIRD_PARTY_NOTICES)",
        ]
    },
    {
        "version": "0.7.2",
        "date": "2026-10-27",
        "changes": [
            "Halo-style home title, centred, no tagline",
            "Home: the title is now a centred Halo-style mark (a ring arc with ticks, angular letters, an orange Forerunner glyph for the A)",
            "the tagline is gone",
        ]
    },
    {
        "version": "0.7.1",
        "date": "2026-10-27",
        "changes": [
            "Home screen wordmark",
            "Home: a wordmark title (recl/\\mr with the slash pair drawn as an accent-gradient A) and a small tagline above the clock",
        ]
    },
    {
        "version": "0.7.0",
        "date": "2026-10-27",
        "changes": [
            "Renamed everywhere to reclmr: files, settings, apps",
            "Name: every file, folder, setting, cookie, storage key and Android package now says reclmr (nothing says the old name except the LICENSE copyright line the MIT licence requires)",
            "Settings: RECLMR_* only, so rename the old-prefix keys in your .env",
            "Command and service: ./reclmr and the reclmr service",
            "Android: new package IDs io.reclmr.app and io.reclmr.pusher (uninstall the old apps",
            "sign in again)",
            "Sign in again once: the session cookie has a new name",
        ]
    },
    {
        "version": "0.6.8",
        "date": "2026-10-27",
        "changes": [
            "README: shorter, current features only, Windows marked experimental",
            "README rewritten: one features list, current music, Files and Android behaviour, Windows marked experimental with a note to set a passcode, no stale test counts",
        ]
    },
    {
        "version": "0.6.7",
        "date": "2026-10-27",
        "changes": [
            "reclmr: README and commands renamed",
            "README: every mention is now reclmr",
            "settings use the RECLMR_ prefix",
            "Command: ./reclmr",
            "Installer: installs create the reclmr service",
            "Android apps are labelled reclmr and reclmr Backup",
        ]
    },
    {
        "version": "0.6.6",
        "date": "2026-10-26",
        "changes": [
            "Onboarding QR asks for the tunnel address when opened on localhost",
            "Onboarding: opened on localhost or a home-network address, the phone QR step now explains a tunnel is needed and makes the QR from the tunnel address you paste, instead of a QR for an address a phone cannot reach",
        ]
    },
    {
        "version": "0.6.5",
        "date": "2026-10-26",
        "changes": [
            "README screenshots without the old name",
            "README: the Logs screenshot is the real Logs page again and the phone strip shows it too",
            "no image shows the old name",
        ]
    },
    {
        "version": "0.6.4",
        "date": "2026-10-26",
        "changes": [
            "Music screenshots in the README",
            "README: Music section with the Spotify theme, the Glossy Black theme and the phone player",
        ]
    },
    {
        "version": "0.6.3",
        "date": "2026-10-26",
        "changes": [
            "Install scripts read the phone address from .env",
            "Install scripts take the phone address from RECLMR_PHONE in .env instead of a built-in default",
            ".env.example documents RECLMR_PHONE",
        ]
    },
    {
        "version": "0.6.2",
        "date": "2026-10-26",
        "changes": [
            "Renamed to Project Reclmr, smoother scrolling, covers load ahead",
            "Name: Project Recl/\\mr (reclmr in files and commands) in the page, install name and README, reclmr on the Android launchers, fork credit to reclmr",
            "Scrolling: covers load two screens ahead, the page layer is released after each slide, correct row height estimate",
            "Android: left-edge back setting is restored reliably, permission re-granted on every install",
        ]
    },
    {
        "version": "0.6.1",
        "date": "2026-10-26",
        "changes": [
            "Uploads, trash and places in Files, streaming quality, lyrics, multi-select playlists, native-feel touches, new backup app",
            "Files: upload from the device, Trash with permanent delete, editable Places, folders can be trashed",
            "Music: streaming quality (transcode cache, slider for Wi-Fi and mobile data), live lyrics line, playing indicator and Playing from playlist, playlist rename and delete with undo",
            "Playlists: select several songs to move or remove, swipe the mini player for next and previous, green tick for songs already in a playlist",
            "Feel: pull to refresh, touch-down feedback, edge swipe back, instant startup from the saved page, artist names in song rows are plain text",
            "Backup app: Holo look, resumable uploads, Wi-Fi only, stop button",
            "Android app: keep the screen on in Now Playing, left back swipe off while open, Liked Songs and Search shortcuts, share text into Search",
        ]
    },
    {
        "version": "0.6.0",
        "date": "2026-10-25",
        "changes": [
            "Music: lyrics, artist photos and banners, Spotify-style player and search; phone backup app",
            "Lyrics under the cover (synced line, romaji for Japanese, LRCLIB fallback) and a desktop lyrics page",
            "Artist photos and banners from Spotify, SoundCloud and Deezer with a picker in the artist menu",
            "Now Playing laid out like Spotify, file format line and details sheet, player is no longer a history step",
            "Playlist delete with Undo, long-press menus on albums/artists/playlists, drag to reorder on desktop, swipe a row to queue",
            "Desktop add-to-playlist card, home screen Now Playing card, SSD usage chip, page-image mode for illustrated PDFs",
            "Phone backup intake (routes/backup.py) and the Reclmr Backup app with a Holo look",
            "Library cached on the phone for an instant music screen, Music reopens where you left it",
        ]
    },
    {
        "version": "0.5.0",
        "date": "2026-10-23",
        "changes": [
            "Gallery, Files browser, Logs, two-step Terminal, XSS hardening",
            "Gallery: iOS/Google-Photos style library with viewer",
            "Files: Finder/Nautilus style browser over the whole machine (opt-in via RECLMR_BROWSE_ROOT)",
            "Terminal needs a TOTP code (scripts/totp_setup.py)",
            "Logs screen with audit trail",
            "CSP: no CDN, no inline scripts, many XSS sinks escaped",
            "Music: glossy and Spotify themes, Connect, visualizer",
            "Router: back/forward navigation",
        ]
    },
    {
        "version": "0.4.1",
        "date": "2026-10-11",
        "changes": [
            "Fix Windows CI (musicgen test file handle)",
            "Tests: close streamed audio before deleting, so the suite passes on Windows",
        ]
    },
    {
        "version": "0.4.0",
        "date": "2026-10-11",
        "changes": [
            "My Lab: whole-homelab overview card in three styles",
            "System screen is now My Lab: one iPhone-sized card for this machine plus paired devices, with Neofetch, Rack and Constellation styles and a screenshot mode",
            "Add devices Bluetooth-style: Find devices on my Wi-Fi, tap Add, check both screens show the same 6-digit number, tap Allow",
            "Device stats travel over HTTPS pinned to each device's own certificate; keys only unlock stats and can be reset anytime",
            "Reclmr stays localhost-only unless you turn on Let other devices add this computer",
            "Headless boxes (Pi, NAS, Proxmox) run a tiny stats-only agent: one command, approves in the terminal, starts on boot",
            "Shows Docker/Podman containers, loaded Ollama models, chosen systemd services and top processes",
            "Fix: opening a #screen link no longer crashes before telemetry loads",
        ]
    },
    {
        "version": "0.3.0",
        "date": "2026-10-11",
        "changes": [
            "Polish + fixes; Liquid UI, Music Generator, Model Advisor, ComfyUI lifecycle",
            "Liquid UI: press-squash, ripples and stretchy AI spread (experimental apps stay hidden, disabled buttons dim again)",
            "Music Generator, AI Model Advisor with one-tap downloads, ComfyUI start/stop/log from the UI, neofetch-style System panel",
            "Fix split GGUF downloads deleting themselves when merged",
            "Fix blank Legos (three.js now from jsdelivr, allowed by CSP)",
            "QR codes generated in the browser (no third-party QR service, tunnel URL stays private)",
            "Fix unstyled onboarding button and broken journal mic icon",
            "Agents Recent Activity shows 'No activity yet.' instead of loading forever",
            "Music/ComfyUI generation polls stop on errors and re-enable the button",
            "XSS hardening: data-* attributes instead of inline onclick values, escaped system/ComfyUI fields, removed duplicate escapeHtml",
            "Service worker no longer caches /api/ responses",
        ]
    },
    {
        "version": "0.2.1",
        "date": "2026-09-07",
        "changes": [
            "Polish pass: TUI non-blocking polls, session caching, agent workflow docs",
            "TUI fetches run in worker threads so a slow/offline app never blocks the UI",
            "TUI session token is cached in memory and invalidated on 401",
            "Fixed session-cache bug that skipped loading the saved session",
            "Added comprehensive AGENTS.md + CLAUDE.md workflow (test/bug/dependency/release protocols) for all agents",
        ]
    },
    {
        "version": "0.2.0",
        "date": "2026-09-06",
        "changes": [
            "TUI dashboard: 'reclmr tui'",
            "'reclmr tui' opens a brutalist terminal dashboard (system, voice, music, devices, logs)",
            "Update panel + 'U' action reuse the verified updater",
            "works even when the app is offline",
            "Optional 'textual' dependency via requirements-tui.txt (friendly one-line hint if missing)",
            "Passcode login handled in-TUI and the session is stored in ~/.config/reclmr",
        ]
    },
    {
        "version": "0.1.0",
        "date": "2026-09-06",
        "changes": [
            "Terminal updates: 'reclmr update' CLI",
            "'reclmr update' command (check / update / rollback) shares the in-app updater's verified logic",
            "install.sh symlinks reclmr into ~/.local/bin so it's on PATH",
        ]
    },
    {
        "version": "0.0.6",
        "date": "2026-09-06",
        "changes": [
            "One-click updates: auto-release pipeline, semver compare, supervised restarts",
            "Updater only offers genuine upgrades (semver compare. No more downgrade offers)",
            "GitHub Action auto-creates a git tag + release for each version bump (no manual tagging)",
            "Manual ./reclmr starts now supervise the app so self-update restarts work without systemd",
            "install.sh warns when the install is not a git checkout (updates need git)",
        ]
    },
    {
        "version": "0.0.5",
        "date": "2026-09-06",
        "changes": [
            "Persistent sessions + XSS hardening via event delegation",
            "Sessions now persist across app restarts (sessions.json, chmod 600)",
            "Refactor inline onclick handlers to data-* attributes in file browser, books, and agents (closes quote-breakout XSS)",
            "ProxyFix trusts the tunnel hop so rate limits/backoff are per-client",
        ]
    },
    {
        "version": "0.0.4",
        "date": "2026-09-06",
        "changes": [
            "Security hardening + polish: fix path traversal in books, XSS sinks, and deploy/config issues",
            "Fix arbitrary file read via books routes (book_id/file traversal)",
            "Fix XSS across terminal, agent logs, file browser, reader, and chat (escaped output + single-quote)",
            "Docker: require passcode + secret, localhost-only port, fix .dockerignore secret leak",
            "Remove localhost.run relay from installer (Tailscale/cloudflared only)",
            "Bump cryptography to 50.0.0 to close 11 known CVEs",
            "Sanitize universe names, reject change_pin in open mode, ProxyFix for per-client limits",
            "Add upload size cap and input validation",
        ]
    },
    {
        "version": "0.0.3",
        "date": "2026-09-06",
        "changes": [
            "Voice agent: drives Hermes natively with a persistent session (falls back to local Ollama/cloud when Hermes isn't installed)",
            "Voice agent: modular STT/LLM/TTS engines configurable from Settings → Voice. No terminal needed",
            "Voice agent: command access tiers (Talk / Basic / Full) with a confirmation for unrestricted access",
            "Voice agent: remembers your conversation, can be named, and shows clear errors instead of failing silently",
            "Voice agent: browser or Whisper speech recognition, Piper or browser speech",
            "Security: fixed open-mode auth bypass on fresh installs (duplicate passcode in .env)",
            "Security: fixed path traversal in the music and file-browser routes",
            "UI: voice overlay now matches the black/white minimalism theme",
            "Settings: change your passcode in-app; library paths apply instantly without restart",
            "Devices: real Tailscale device list with names, OS, and online status",
            "Fixes: TTS autoplay on phones, stuck 'speaking' state, book-reader crash, duplicate HTML cleanup",
        ]
    },
    {
        "version": "0.0.2",
        "date": "2026-08-19",
        "changes": [
            "Security: opaque session tokens replace the PIN cookie. The passcode is never stored in the browser",
            "Security: CSRF protection on all state-changing requests",
            "Security: WebSocket terminal/voice sockets require the session token (works over tunnels now)",
            "Security: quick commands run shell-free (allowlisted argv table, no shell=True)",
            "Security: brute-force backoff + rate limits on login; 8-digit passcode default",
            "Security: removed third-party localhost.run relay, Tailscale Funnel only",
            "Security: binds 127.0.0.1 by default; loud warning otherwise",
            "Security: CSP, X-Frame-Options, nosniff, Referrer-Policy, Permissions-Policy headers",
            "Books: correct chapter counts per book (no more 30-chapter cap)",
            "Books: reading position syncs across devices (phone and laptop resume the same spot)",
            "Books: cover generator uses cross-platform fonts",
            "AI chat: consistent default model, input caps, real error messages from summarize/Q&A",
            "Cross-platform: real OS detection (Debian/Fedora/macOS/Windows)",
            "Windows: setup.ps1 installer + reclmr.ps1 lifecycle wrapper; terminal degrades gracefully",
            "Tests: 74 security tests (auth, CSRF, WebSocket, allowlist, traversal, symlinks) + CI on Ubuntu/macOS/Windows",
        ]
    },
    {
        "version": "0.0.1",
        "date": "2026-08-14",
        "changes": [
            "First public release. Experimental alpha",
            "Report issues on GitHub",
            ".env now loaded on manual start (not just systemd)",
            "Settings: library paths save to .env for real",
            "AI chat surfaces model errors instead of hanging",
            "Universe: fixed duplicated empty-state message",
            "Projects: onboarding empty state",
            "ComfyUI: offline install guidance",
            "Notifications built from real system stats",
            "App writes request logs (Logs screen works)",
            "Safari share sheet crash fixed",
            "First-run onboarding walkthrough added",
        ]
    },
]


def _current_entry():
    """Changelog entry matching VERSION; falls back to the newest entry."""
    for entry in CHANGELOG:
        if entry.get('version') == VERSION:
            return entry
    return CHANGELOG[0] if CHANGELOG else {"version": VERSION, "date": "", "changes": []}


@bp.route('/api/version')
def get_version():
    """Return current version and changelog."""
    current = _current_entry()
    return jsonify({
        "version": current["version"],
        "date": current["date"],
        "changelog": CHANGELOG,
    })
