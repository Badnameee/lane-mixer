from __future__ import annotations

import functools

from pyglet.graphics import Group
from pyglet_gamemaker import Scene, colors
from pyglet_gamemaker.collision import Rect

from .. import Settings, SongInfo, judgement
from ..components import Referee
from ..note import Note, SkinlessNote


class Level(Scene):
	"""Scene for when playing a level."""

	notes: list[dict[int, SkinlessNote]]
	note_width: float
	cab: list[list[Rect]]

	def initialize(self) -> None:  # noqa: D102

		self.cab_group = Group()

		self.ref = Referee(self.window)
		self.ref.push_handlers(self)
		self.notes = []

	def set_note_y(self, note: SkinlessNote) -> None:
		"""Set y position of given note."""
		note.y = (
			self.judgement_bar.y
			- ((SongInfo.clock.time() - note.note.time) / self.note_speed)
			* self.height_above_judgement_bar
		)

	def get_lane_center(self, lane_num: int, num_lanes: int | None = None) -> float:
		"""Get the center of the given lane.

		Args:
			lane_num (int):
				The lane number
			num_lanes (int, optional):
				The number of lanes, used to get left and right.
				Defaults to `SongInfo.num_lanes - 1`.

		Returns:
			float: _description_
		"""
		if num_lanes is None:
			num_lanes = SongInfo.num_lanes
		return self.window.width / 2 + self.note_width * (  # type: ignore[no-any-return]
			lane_num - (num_lanes - 1) / 2
		)

	def on_update(self) -> None:  # noqa: D102
		# print(SongInfo.clock.time())
		for lane in self.notes:
			for note in lane.values():
				self.set_note_y(note)

	def on_note_visual_enter(self, note: Note) -> None:  # noqa: D102
		print(f'Note Visible @ ~{SongInfo.clock.time()}: {note.lane_num}, {note}')
		self.notes[note.lane_num][note.note_num] = curr_note = self.note_templates[note.lane_num](
			note=note
		)
		self.set_note_y(curr_note)

	def on_note_visual_exit(self, note: Note) -> None:  # noqa: D102
		print(f'Note Invisible @ ~{SongInfo.clock.time()}: {note.lane_num}, {note}')
		if note.note_num in self.notes[note.lane_num]:
			self.notes[note.lane_num].pop(note.note_num)

	def on_hit(  # noqa: D102
		self, judgement: judgement.Judgement, time: float, diff: float, note: Note
	) -> None:
		print(f'Hit @ {time} ({judgement.name}): {note.lane_num}, {note}')
		self.notes[note.lane_num].pop(note.note_num)

	def on_miss(self, note: Note) -> None:  # noqa: D102
		print(f'Miss @ ~{SongInfo.clock.time()}: {note.lane_num}, {note}')

	def on_blank_press(self, lane_num: int) -> None:  # noqa: D102
		print(f'Blank @ ~{SongInfo.clock.time()}: {lane_num}')

	def enable(self) -> None:  # noqa: D102
		self.ref.load('HIGH5LANDER')
		self.ref.start()

		self.notes = [{} for _ in range(SongInfo.num_lanes)]

		self.height_above_judgement_bar = (
			1 - Settings.judgement_bar_height_scale
		) * self.window.height
		self.note_speed = Settings.note_speed_const / Settings.note_speed_scale
		self.note_width = (
			Settings.note_width_scale * Settings.note_width_const * self.window.width
		)
		self.note_height = (
			Settings.note_height_scale * Settings.note_height_const * self.window.height
		)

		self.note_templates = [
			functools.partial(
				SkinlessNote,
				x=self.get_lane_center(lane_num),
				width=self.note_width,
				height=self.note_height,
				color=colors.WHITE,
				scene=self,
			)
			for lane_num in range(SongInfo.num_lanes)
		]

		# Create cab
		self.cab_left = self.window.width / 2 - self.note_width * SongInfo.num_lanes / 2
		self.cab_right = (
			self.window.width / 2 + self.note_width * SongInfo.num_lanes / 2
		)
		self.cab = []
		for lane_num in range(SongInfo.num_lanes):
			self.cab.append([])
			# Left side
			self.cab[-1].append(
				Rect(
					f'Cab|Lane{lane_num}|Left',
					self.get_lane_center(lane_num, SongInfo.num_lanes + 1),
					0,
					1,
					self.window.height,
					colors.WHITE if lane_num == 0 else colors.GRAY,
					scene=self,
					dispatch=False,
					auto_collide=False,
				)
			)
			# Right side
			self.cab[-1].append(
				Rect(
					f'Cab|Lane{lane_num}|Left',
					self.get_lane_center(lane_num + 1, SongInfo.num_lanes + 1) - 1,
					0,
					1,
					self.window.height,
					colors.WHITE if lane_num == SongInfo.num_lanes - 1 else colors.GRAY,
					scene=self,
					dispatch=False,
					auto_collide=False,
				)
			)

		# Create judgement bar
		self.judgement_bar = Rect(
			'JudgementBar',
			self.window.width / 2,
			Settings.judgement_bar_height_scale * self.window.height,
			self.cab_right - self.cab_left,
			2,
			colors.GRAY,
			scene=self,
			anchor=('.5', '.5'),
			dispatch=False,
			auto_collide=False,
		)

	def disable(self) -> None:  # noqa: D102
		self.ref.end()
