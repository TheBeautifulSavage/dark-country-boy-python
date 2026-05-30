from setuptools import setup, find_packages

setup(
    name="dark-country-boy",
    version="1.0.0",
    description="Dark Country Boy — Independent artist with 70 albums, 1481 songs. Stream on Spotify and Apple Music.",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Dark Country Boy",
    author_email="music@darkcountryboy.net",
    url="https://darkcountryboy.net",
    project_urls={
        "Spotify": "https://open.spotify.com/artist/4TQMuCjeTbhqvPinWKqRAv",
        "Apple Music": "https://music.apple.com/us/artist/dark-country-boy/1818551005",
        "Official Site": "https://darkcountryboy.net",
        "Dark Country Music": "https://darkcountrymusic.net",
        "Dark Blues": "https://darkblues.net",
        "Gothic Country": "https://gothiccountrymusic.com",
        "Dark Americana": "https://darkamericana.net",
        "Outlaw Country": "https://outlawcountryboy.com",
    },
    keywords="dark country outlaw country americana dark blues gothic country music streaming independent artist",
    classifiers=[
        "Topic :: Multimedia :: Sound/Audio",
        "Topic :: Other/Nonlisted Topic",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
    ],
    packages=find_packages(),
    python_requires=">=3.6",
)
