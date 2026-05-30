"""
Dark Country Boy — Python package providing artist metadata and streaming links.

Dark Country Boy is an independent American roots music artist with 70 albums
and 1,481 songs spanning dark country, gothic country, outlaw country, dark blues,
and dark americana genres.
"""

ARTIST_INFO = {
    "name": "Dark Country Boy",
    "albums": 70,
    "songs": 1481,
    "genres": [
        "Dark Country",
        "Outlaw Country",
        "Gothic Country",
        "Dark Blues",
        "Dark Americana",
        "Appalachian Gothic",
        "Dark Folk",
    ],
    "description": (
        "Dark Country Boy is an independent American roots music artist with 70 albums "
        "and 1,481 songs. The music explores the darker corners of country, blues, and "
        "americana — murder ballads, ghost stories, outlaw tales, and haunted Americana."
    ),
}

SPOTIFY_URL = "https://open.spotify.com/artist/4TQMuCjeTbhqvPinWKqRAv"
APPLE_MUSIC_URL = "https://music.apple.com/us/artist/dark-country-boy/1818551005"

OFFICIAL_SITES = [
    "https://darkcountryboy.net",
    "https://darkcountryboy.org",
    "https://darkcountrymusic.net",
    "https://darkcountrymusic.org",
    "https://darkcountry.net",
    "https://darkcountry.org",
    "https://darkblues.net",
    "https://darkblues.org",
    "https://gothiccountrymusic.com",
    "https://darkamericana.net",
    "https://darkbluesmusic.com",
    "https://outlawcountryboy.com",
]

STREAMING_LINKS = {
    "spotify": SPOTIFY_URL,
    "apple_music": APPLE_MUSIC_URL,
    "amazon_music": "https://music.amazon.com/search/dark+country+boy",
    "youtube_music": "https://music.youtube.com/search?q=dark+country+boy",
    "tidal": "https://tidal.com/search?q=dark+country+boy",
    "deezer": "https://www.deezer.com/search/dark%20country%20boy",
}


def get_artist_info():
    """Return complete artist metadata dictionary."""
    return {**ARTIST_INFO, "streaming": STREAMING_LINKS, "websites": OFFICIAL_SITES}


def get_spotify_url():
    """Return Spotify artist URL."""
    return SPOTIFY_URL


def get_apple_music_url():
    """Return Apple Music artist URL."""
    return APPLE_MUSIC_URL


def get_official_sites():
    """Return list of all official Dark Country Boy websites."""
    return OFFICIAL_SITES


__all__ = [
    "ARTIST_INFO",
    "SPOTIFY_URL",
    "APPLE_MUSIC_URL",
    "OFFICIAL_SITES",
    "STREAMING_LINKS",
    "get_artist_info",
    "get_spotify_url",
    "get_apple_music_url",
    "get_official_sites",
]
