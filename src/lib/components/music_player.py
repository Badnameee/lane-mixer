from __future__ import annotations

import time
from typing import TYPE_CHECKING

import pyglet
from pyglet.clock import Clock
from pyglet.media.player import Player

from .. import SongInfo
from ..resources import asset_loader

if TYPE_CHECKING:
	from pyglet.media import Source


class MusicPlayer:
	"""Component responsible for playing chart song.

	Handles:
	- `.on_start()`
	- `.on_end()`
	- `.on_song_load()`
	"""

	#* Instance vars
	player: Player
	curr_song: Source
	start_time: float

	def __init__(self) -> None:
		"""Create a music player."""
		self.player = Player()
		self.start_time = time.perf_counter()
		SongInfo.clock = Clock(self.get_time)

		SongInfo.push_handlers(on_song_load=self.on_song_load)

	def get_time(self) -> float:
		"""Custom time function to handle different states during play."""  # noqa: D401
		# Normal play, convert to ms
		if self.player.playing:
			return SongInfo.offset + self.player.time * 1000
		# Not playing but song loaded, means waiting for offset
		# 	Calculate offset and return negative time
		if self.player.source is not None:
			return (time.perf_counter() - self.start_time) * 1000 - SongInfo.offset
		# Edge case (song not even loaded)
		return 0

	def start_song(self, dt: float) -> None:
		"""Start the song audio and set song info attribute."""
		self.player.play()
		SongInfo.playing = True

	def on_start(self) -> None:  # noqa: D102
		self.start_time = time.perf_counter()
		pyglet.clock.schedule_once(self.start_song, SongInfo.offset / 1000)

	def on_end(self) -> None:  # noqa: D102
		self.player.pause()
		self.player.next_source()

	def on_song_load(self) -> None:  # noqa: D102
		self.curr_song = asset_loader.media(SongInfo.song_path.as_posix())
		self.player.queue(self.curr_song)
		self.player.volume = 0.2
