from __future__ import annotations

from pathlib import Path

import pyglet

from lib import SongInfo
from lib.composer import Composer
from lib.music_player import MusicPlayer
from lib.judge import Judge


def on_new_note(lane_num: int, note: float) -> None:
	print(f'Note @ {SongInfo.clock.time()}: {lane_num}, {note}')

def on_hit(lane_num: int, note: float) -> None:
	print(f'Hit @ {SongInfo.clock.time()}: {lane_num}, {note}')

def on_miss(lane_num: int, note: float) -> None:
	print(f'Miss @ {SongInfo.clock.time()}: {lane_num}, {note}')

def on_blank_press(lane_num: int, note: float) -> None:
	print(f'Blank @ {SongInfo.clock.time()}: {lane_num}, {note}')


def update(dt: float) -> None:
	composer.update()

music_player = MusicPlayer()
composer = Composer()
judge = Judge()

composer.push_handlers(on_new_note)
composer.push_handlers(judge.on_new_note, judge.on_passed_note)
judge.push_handlers(on_hit, on_miss, on_blank_press)

SongInfo.load_song(Path('HIGH5LANDER.mp3'))
SongInfo.load_chart(Path('HIGH5LANDER.json'))

music_player.on_start()
composer.on_start()
judge.on_start()

pyglet.clock.schedule_interval(update, 1/600)
pyglet.app.run()
