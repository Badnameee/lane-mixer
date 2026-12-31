from __future__ import annotations

from pathlib import Path

import pyglet

from lib import SongInfo
from lib.composer import Composer
from lib.music_player import MusicPlayer


def on_new_note(lane_num: int, note: float) -> None:
	print(SongInfo.clock.time())
	print(lane_num, note)


def update(dt: float) -> None:
	composer.update()


SongInfo.song_path = Path('HIGH5LANDER.mp3')
SongInfo.chart_path = Path('HIGH5LANDER.json')
SongInfo.load_chart()
music_player = MusicPlayer()
composer = Composer(on_new_note=on_new_note)

composer.on_song_load()
music_player.start()
composer.start()

pyglet.clock.schedule_interval(update, 1/600)
pyglet.app.run()
