from __future__ import annotations

from pyglet.clock import Clock
from pyglet.media.player import Player

from . import SongInfo
from .resources import asset_loader


class MusicPlayer:
	def __init__(self) -> None:
		self.player = Player()
		SongInfo.clock = Clock(self.player._timer.get_time)

	def start(self) -> None:
		self.curr_song = asset_loader.media(('songs' / SongInfo.song_path).as_posix())
		self.player.queue(self.curr_song)
		self.player.volume = 0.2
		self.player.play()

	def end(self) -> None:
		self.player.next_source()
