from __future__ import annotations

from pathlib import Path

import pyglet
from pyglet_gamemaker import Window

from lib import SongInfo
from lib.referee import Referee
from lib.scenes.level import Level
from lib.settings import Settings


def on_new_note(lane_num: int, note: float) -> None:
	print(f'Note @ ~{SongInfo.clock.time()}: {lane_num}, {note}')


def on_hit(judgement: str, time: float, lane_num: int, note: float) -> None:
	print(f'Hit @ {time} ({judgement}): {lane_num}, {note}')


def on_miss(lane_num: int, note: float) -> None:
	print(f'Miss @ ~{SongInfo.clock.time()}: {lane_num}, {note}')


def on_blank_press(lane_num: int) -> None:
	print(f'Blank @ ~{SongInfo.clock.time()}: {lane_num}')


window = Window()
window.add_scene(Level('test'))

Settings.load(Path('default.json'))

ref = Referee(window)
ref.composer.push_handlers(on_new_note)
ref.judge.push_handlers(on_hit, on_miss, on_blank_press)

ref.load()
ref.start()
window.run()
