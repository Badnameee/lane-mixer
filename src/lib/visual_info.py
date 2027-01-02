from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from . import Settings

if TYPE_CHECKING:
	from pyglet_gamemaker import Window


@dataclass(init=False)
class _VisualInfo:
	note_speed: float
	note_width: float
	note_height: float

	height_above_bar: float
	height_below_bar: float
	judgement_bar_y: float

	time_above_bar: float
	time_below_bar: float
	visual_time_above_bar: float
	visual_time_below_bar: float

	def update(self, window: Window) -> None:
		self.note_speed = Settings.note_speed_const / Settings.note_speed_scale
		self.note_width = (
			Settings.note_width_scale * Settings.note_width_const * window.width
		)
		self.note_height = (
			Settings.note_height_scale * Settings.note_height_const * window.height
		)

		self.height_below_bar = Settings.judgement_bar_height_scale * window.height
		self.judgement_bar_y = self.height_below_bar
		self.height_above_bar = window.height - self.judgement_bar_y

		self.time_above_bar = Settings.note_speed_const / Settings.note_speed_scale
		self.time_below_bar = self.time_above_bar / (
			(1 - Settings.judgement_bar_height_scale)
			/ Settings.judgement_bar_height_scale
		)

		# note_height * anchor_y
		self.visual_time_above_bar = self.time_above_bar * (1 + (self.note_height * 0.5 / self.height_above_bar))
		self.visual_time_below_bar = self.time_below_bar * (1 + (self.note_height * 0.5 / self.height_above_bar))

VisualInfo = _VisualInfo()
