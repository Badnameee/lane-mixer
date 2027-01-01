from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from .resources import data_loader

if TYPE_CHECKING:
	from typing import Any


@dataclass(init=False)
class _Settings:
	path: Path
	_settings: dict[Any, Any]
	keybinds: list[int]
	ghost_notes: bool
	note_speed_scale: float
	note_width_scale: float
	note_height_scale: float
	judgement_bar_height_scale: float

	variables_path: Path
	_variable_settings: dict[Any, Any]
	note_speed_const: int
	note_width_const: int
	note_height_const: int

	def load(self, path: Path) -> None:
		self.path = 'settings' / path
		with data_loader.file(self.path.as_posix()) as file:
			self._settings = settings = json.load(file)
			self.keybinds = settings['keybinds']
			self.ghost_notes = settings['ghostNotes']
			self.note_speed_scale = settings['noteSpeedScale']
			self.note_width_scale = settings['noteWidthScale']
			self.note_height_scale = settings['noteHeightScale']
			self.judgement_bar_height_scale = settings['judgementBarHeightScale']

	def load_variables(self, path: Path) -> None:
		self.path = path
		with data_loader.file(self.path.as_posix()) as file:
			self._variable_settings = settings = json.load(file)
			self.note_speed_const = settings['noteSpeedConst']
			self.note_width_const = settings['noteWidthConst']
			self.note_height_const = settings['noteHeightConst']


Settings = _Settings()
Settings.load(Path('default.json'))
Settings.load_variables(Path('variables.json'))
