from typing import TYPE_CHECKING
from pyglet.media.player import Player
from .resources import asset_loader

if TYPE_CHECKING:
	from pathlib import Path


class MusicPlayer:
	def __init__(self, song_path: Path) -> None:
		self.song_path = song_path
		self.player = Player()

	def start(self) -> None:
		self.curr_song = asset_loader.media(str(self.song_path / 'songs'))
		self.player.queue(self.curr_song)
		self.player.volume = 0.2
		self.player.play()

	def end(self) -> None:
		self.player.next_source()
