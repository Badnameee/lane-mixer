from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from .resources import data_loader

if TYPE_CHECKING:
	from typing import Any

	from pyglet_gamemaker.types import Color


@dataclass(init=False)
class _Settings:
	settings_path: Path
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
	judgement_color: dict[str, Color]
	judgement_scale: dict[str, float]
	judgement_display_length: float
	judgement_fade_in_length: float
	judgement_fade_out_length: float

	def load(self, path: Path) -> None:
		self.settings_path = 'settings' / path
		with data_loader.file(self.settings_path.as_posix()) as file:
			self._settings = settings = json.load(file)
			self.keybinds = settings['keybinds']
			self.ghost_notes = settings['ghostNotes']
			self.note_speed_scale = settings['noteSpeedScale']
			self.note_width_scale = settings['noteWidthScale']
			self.note_height_scale = settings['noteHeightScale']
			self.judgement_bar_height_scale = settings['judgementBarHeightScale']

	def load_variables(self, path: Path) -> None:
		self.variables_path = path
		with data_loader.file(self.variables_path.as_posix()) as file:
			self._variable_settings = settings = json.load(file)
			self.note_speed_const = settings['noteSpeedConst']
			self.note_width_const = settings['noteWidthConst']
			self.note_height_const = settings['noteHeightConst']
			self.judgement_color = settings['judgementColor']
			self.judgement_scale = settings['judgementScale']
			self.judgement_display_length = settings['judgementDisplayLength']
			self.judgement_fade_in_length = settings['judgementFadeInLength']
			self.judgement_fade_out_length = settings['judgementFadeOutLength']


Settings = _Settings()
Settings.load(Path('default.json'))
Settings.load_variables(Path('variables.json'))
