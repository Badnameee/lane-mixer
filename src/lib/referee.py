from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import pyglet
from pyglet_gamemaker.event_dispatcher import EventDispatcher

from . import SongInfo
from .composer import Composer
from .controller import Controller
from .judge import Judge
from .music_player import MusicPlayer
from .settings import Settings

if TYPE_CHECKING:
	from pyglet_gamemaker import Window


class Referee(EventDispatcher):
	EVENT_TYPES = 'on_start', 'on_end', 'on_pause', 'on_update'

	def __init__(self, window: Window) -> None:

		# Create components
		self.music_player = MusicPlayer()
		self.composer = Composer()
		self.controller = Controller(window, Settings.keybinds)
		self.judge = Judge()

		# Handle events
		self.register_events()
		self.composer.push_handlers(self.judge)
		self.controller.push_handlers(self.judge)
		self.judge.push_handlers(self)
		self.push_handlers(self.music_player)
		self.push_handlers(self.composer)
		self.push_handlers(self.controller)
		self.push_handlers(self.judge)

		# Create stats
		self.judgements = []
		self.timings = []
		self.acc = 100
		self.max_combo = self.combo = 0

	def load(self) -> None:
		SongInfo.load_song(Path('HIGH5LANDER.mp3'))
		SongInfo.load_chart(Path('HIGH5LANDER.json'))

	def calculate_stats(self) -> None:
		total_acc = 0
		for judgement in self.judgements:
			if judgement == 'Perfect':
				total_acc += 100
		self.acc = total_acc / len(self.judgements)
		print(self.acc)

		self.max_combo = max(self.max_combo, self.combo)

	def on_hit(self, judgement: str, time: float, lane_num: int, note: float) -> None:
		self.judgements.append(judgement)
		self.timings.append(time - note)
		self.calculate_stats()

	def on_miss(self, lane_num: int, note: float) -> None:
		self.judgements.append('Miss')
		self.calculate_stats()

	def update(self, dt: float) -> None:
		self.dispatch_event('on_update')

	def start(self) -> None:
		self.dispatch_event('on_start')
		pyglet.clock.schedule_interval(self.update, 1 / 600)

	def end(self) -> None:
		self.dispatch_event('on_end')

	def pause(self) -> None:
		self.dispatch_event('on_pause')
