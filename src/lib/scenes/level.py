from __future__ import annotations

import functools
from typing import TYPE_CHECKING

from pyglet.graphics import Group
from pyglet_gamemaker import Scene, colors
from pyglet_gamemaker.collision import Rect as RectType
from pyglet_gamemaker.gui import Text

from .. import Rect, Settings, SongInfo, judgement
from ..components import Referee
from ..note import Note, SkinlessNote

if TYPE_CHECKING:
	from collections.abc import Callable


class Level(Scene):
	"""Scene for when playing a level."""

	notes: list[dict[int, SkinlessNote]]
	"""Stores all notes on screen by lane, 2D array"""
	note_templates: list[Callable[[Note], SkinlessNote]]
	"""Stores a note template for each lane to easily create notes"""
	cab: list[list[RectType]]
	"""Cab UI by lane"""
	judgement_bar: RectType
	"""The judgement bar line"""

	combo_meter: Text
	"""Combo meter display"""
	acc_meter: Text
	"""Accuracy display"""

	height_above_judgement_bar: float
	"""The height from the judgement bar to the top of the screen"""
	note_speed: float
	"""Speed in px"""
	note_width: float
	"""Width in px"""
	note_height: float
	"""Height in px"""

	def initialize(self) -> None:  # noqa: D102

		self.cab_group = Group(0, self.main_group)
		self.judgement_bar_group = Group(1, self.main_group)
		self.note_group = Group(2, self.main_group)

		self.ref = Referee(self.window)
		self.ref.push_handlers(self)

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
		self.notes = []
		self.note_templates = []
		self.cab = []

		# Create judgement bar
		self.judgement_bar = Rect(
			'JudgementBar',
			self.window.width / 2,
			Settings.judgement_bar_height_scale * self.window.height,
			1,
			2,
			colors.GRAY,
			scene=self,
			group=self.judgement_bar_group,
			anchor=('.5', '.5'),
		)

		# Create stat meters
		self.combo_meter = Text(
			'ComboMeter',
			'0',
			self.window.width / 2,
			self.window.height * 3 / 4,
			scene=self,
			anchor=('.5', '.5'),
			font_info=(None, 40),
		)
		self.acc_meter = Text(
			'AccMeter',
			'100%',
			self.window.width / 2,
			self.window.height * 1 / 2,
			scene=self,
			anchor=('.5', '.5'),
		)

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
		self.combo_meter.text = str(self.ref.combo)
		self.acc_meter.text = f'{self.ref.acc:.2f}%'

	def on_note_visual_enter(self, note: Note) -> None:  # noqa: D102
		print(f'Note Visible @ ~{SongInfo.clock.time()}: {note.lane_num}, {note}')
		curr_note = self.note_templates[note.lane_num](note)
		self.set_note_y(curr_note)
		self.notes[note.lane_num][note.note_num] = curr_note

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

		self.note_templates = [
			functools.partial(
				SkinlessNote,
				x=self.get_lane_center(lane_num),
				width=self.note_width,
				height=self.note_height,
				color=colors.WHITE,
				scene=self,
				group=self.note_group,
			)
			for lane_num in range(SongInfo.num_lanes)
		]

		# Create cab
		self.cab.clear()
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
					group=self.cab_group,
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
					group=self.cab_group,
				)
			)

		# Reset already created objects
		self.judgement_bar.width = self.cab[-1][-1].x - self.cab[0][0].x
		self.combo_meter.text = '0'
		self.acc_meter.text = '100%'

	def disable(self) -> None:  # noqa: D102
		self.ref.end()
