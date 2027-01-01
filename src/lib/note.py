from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from pyglet.graphics import Group
from pyglet_gamemaker.collision import Rect

if TYPE_CHECKING:
	from pyglet_gamemaker import Scene
	from pyglet_gamemaker.types import Color


@dataclass
class Note:
	lane_num: int
	note_num: int
	time: float


class SkinlessNote(Rect):
	def __init__(
		self,
		note: Note,
		x: float,
		width: float,
		height: float,
		color: Color,
		scene: Scene,
		group: Group,
	) -> None:
		super().__init__(
			f'Note|{note.lane_num}{note.note_num}',
			x,
			0,
			width,
			height,
			color,
			scene=scene,
			group=group,
			anchor=('.5', '.5'),
			dispatch=False,
			auto_collide=False,
		)

		self.note = note

	def __repr__(self) -> str:
		return f'SkinlessNote: {self.note} @ {self.y:.2f}'
