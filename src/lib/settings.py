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

	def load(self, path: Path) -> None:
		self.path = 'settings' / path
		with data_loader.file(self.path.as_posix()) as file:
			self._settings = settings = json.load(file)
			self.keybinds = settings['keybinds']
			self.ghost_notes = settings['ghostNotes']


Settings = _Settings()
Settings.load(Path('default.json'))
