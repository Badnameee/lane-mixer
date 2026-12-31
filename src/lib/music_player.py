from __future__ import annotations

import time

import pyglet
from pyglet.clock import Clock
from pyglet.media.player import Player

from . import SongInfo
from .resources import asset_loader


class MusicPlayer:
	start_time: float

	def __init__(self) -> None:
		self.player = Player()
		self.start_time = time.perf_counter()
		SongInfo.clock = Clock(self.get_time)

	def get_time(self) -> float:
		if self.player.playing:
			return SongInfo.offset + self.player.time * 1000
		return (time.perf_counter() - self.start_time) * 1000 - SongInfo.offset

	def start(self) -> None:
		self.start_time = time.perf_counter()
		self.curr_song = asset_loader.media(('songs' / SongInfo.song_path).as_posix())
		self.player.queue(self.curr_song)
		self.player.volume = 0.2
		pyglet.clock.schedule_once(lambda dt: self.player.play(), SongInfo.offset / 1000)

	def end(self) -> None:
		self.player.next_source()
