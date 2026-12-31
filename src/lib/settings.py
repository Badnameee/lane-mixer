from __future__ import annotations

import json
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
	from pathlib import Path
	from typing import Any


@dataclass(init=False)
class _Settings:
	path: Path
	_settings: dict[Any, Any]
	keybinds: list[int]

	def load(self) -> None:
		with open(('settings' / self.path).as_posix()) as file:
			self._settings = settings = json.load(file)
			self.keybinds = settings['keybinds']


Settings = _Settings()
