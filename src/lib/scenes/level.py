from __future__ import annotations

from pyglet_gamemaker import Scene

from .. import SongInfo, judgement
from ..components import Referee


class Level(Scene):
	"""Scene for when playing a level."""

	def initialize(self) -> None:  # noqa: D102
		self.ref = Referee(self.window)
		self.ref.push_handlers(self)

	def on_note_visual_enter(self, lane_num: int, note: float) -> None:  # noqa: D102
		print(f'Note Visible @ ~{SongInfo.clock.time()}: {lane_num}, {note}')

	def on_note_visual_exit(self, lane_num: int, note: float) -> None:  # noqa: D102
		print(f'Note Invisible @ ~{SongInfo.clock.time()}: {lane_num}, {note}')

	def on_hit(  # noqa: D102
		self, judgement: judgement.Judgement, time: float, lane_num: int, note: float
	) -> None:
		print(f'Hit @ {time} ({judgement.name}): {lane_num}, {note}')

	def on_miss(self, lane_num: int, note: float) -> None:  # noqa: D102
		print(f'Miss @ ~{SongInfo.clock.time()}: {lane_num}, {note}')

	def on_blank_press(self, lane_num: int) -> None:  # noqa: D102
		print(f'Blank @ ~{SongInfo.clock.time()}: {lane_num}')

	def enable(self) -> None:  # noqa: D102
		self.ref.load('HIGH5LANDER')
		self.ref.start()

	def disable(self) -> None:  # noqa: D102
		self.ref.end()
