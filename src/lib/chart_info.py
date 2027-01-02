from __future__ import annotations

import json
from dataclasses import dataclass
from typing import TYPE_CHECKING

from pyglet_gamemaker.event_dispatcher import EventDispatcher

from .resources import data_loader

if TYPE_CHECKING:
	from pathlib import Path
	from typing import Any

	from pyglet.clock import Clock


@dataclass(init=False)
class _ChartInfo(EventDispatcher):
	EVENT_TYPES = 'on_song_load', 'on_chart_load'

	song_path: Path
	chart_path: Path
	data: dict[Any, Any]

	clock: Clock

	name: str
	bpm: float
	beat_length: float
	num_lanes: int
	offset: float
	timing_window: list[float]

	playing: bool

	def __init__(self) -> None:
		self.register_events()

	def load_song(self, song_path: Path) -> None:
		self.song_path = 'songs' / song_path
		self.dispatch_event('on_song_load')

	def load_chart(self, chart_path: Path) -> None:
		self.chart_path = 'charts' / chart_path
		with data_loader.file(self.chart_path.as_posix()) as file:
			self.data = data = json.load(file)

			self.name = data['name']
			self.bpm = data['bpm']
			self.beat_length = 60000 / self.bpm  # in ms
			self.num_lanes = data['lanes']
			self.offset = data['offset']
			self.timing_window = data['timingWindow']
		self.dispatch_event('on_chart_load')


ChartInfo = _ChartInfo()
