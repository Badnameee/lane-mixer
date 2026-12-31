from __future__ import annotations

import json
from dataclasses import dataclass
from typing import TYPE_CHECKING

from .resources import data_loader

if TYPE_CHECKING:
	from pathlib import Path
	from typing import Any

	from pyglet.clock import Clock


@dataclass(init=False)
class _SongInfo:
	song_path: Path
	chart_path: Path
	data: dict[Any, Any]

	clock: Clock

	name: str
	bpm: float
	beat_length: float
	num_lanes: int
	offset: float
	timing_window: float

	def load_chart(self) -> None:
		with data_loader.file(('charts' / SongInfo.chart_path).as_posix()) as file:
			self.data = data = json.load(file)

			self.name = data['name']
			self.bpm = data['bpm']
			self.beat_length = 60000 / self.bpm # in ms
			self.num_lanes = data['lanes']
			self.offset = data['offset']
			self.timing_window = data['timingWindow']


SongInfo = _SongInfo()
