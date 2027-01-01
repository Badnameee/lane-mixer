from __future__ import annotations

from pyglet_gamemaker import Scene

from .. import Referee, SongInfo, judgement


class Level(Scene):
	"""Scene for when playing a level."""
	def initialize(self) -> None:  # noqa: D102
		self.ref = Referee(self.window)
		self.ref.push_handlers(self)

	def on_new_note(self, lane_num: int, note: float) -> None:  # noqa: D102
		print(f'Note @ ~{SongInfo.clock.time()}: {lane_num}, {note}')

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
