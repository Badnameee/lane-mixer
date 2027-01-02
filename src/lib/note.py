from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from pyglet.graphics import Group
from pyglet_gamemaker.collision import Rect

from . import ChartInfo, VisualInfo

if TYPE_CHECKING:
	from pyglet_gamemaker import Scene
	from pyglet_gamemaker.types import Color


@dataclass
class Note:
	"""A single note on a chart."""
	lane_num: int
	note_num: int
	time: float


class SkinlessNote(Rect):
	"""A note with no skin (a rectangle)."""
	def __init__(
		self,
		note: Note,
		x: float,
		color: Color,
		scene: Scene,
		group: Group,
	) -> None:
		"""Create a skinless note.
		
		Args:
			note (Note):
				The note to render
			x (float):
				X pos
			color (Color):
				Color of note
			scene (Scene):
				Scene note is on
			group (Group):
				Group note is drawn in
		"""
		self.note = note

		super().__init__(
			f'Note|{note.lane_num}{note.note_num}',
			x,
			0,
			VisualInfo.note_width,
			VisualInfo.note_height,
			color,
			scene=scene,
			group=group,
			anchor=('.5', '.5'),
			dispatch=False,
			auto_collide=False,
		)
		self.update()

	def update(self) -> None:
		"""Update y position based on chart time."""
		self.y = (
			VisualInfo.judgement_bar_y
			- ((ChartInfo.clock.time() - self.note.time) / VisualInfo.note_speed)
			* VisualInfo.height_above_bar
		)

	def __repr__(self) -> str:
		return f'SkinlessNote: {self.note} @ {self.y:.2f}'
