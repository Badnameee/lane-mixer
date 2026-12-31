from __future__ import annotations

from pathlib import Path

from lib import SongInfo
from lib.composer import Composer
from lib.music_player import MusicPlayer

SongInfo.song_path = Path('HIGH5LANDER.mp3')
SongInfo.chart_path = Path('HIGH5LANDER.json')
SongInfo.load_chart()
music_player = MusicPlayer()
composer = Composer()

composer.on_song_load()
music_player.start()
# composer.start()
