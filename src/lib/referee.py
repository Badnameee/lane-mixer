from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import pyglet
from pyglet_gamemaker.event_dispatcher import EventDispatcher

from . import Composer, Controller, Judge, MusicPlayer, Settings, SongInfo

if TYPE_CHECKING:
	from pyglet_gamemaker import Window


class Referee(EventDispatcher):
	EVENT_TYPES = (
		('on_start', 'on_end', 'on_pause', 'on_resume', 'on_update')
		+ Composer.EVENT_TYPES
		+ Controller.EVENT_TYPES
		+ Judge.EVENT_TYPES
	)

	UPDATE_DT = 1 / 600

	def __init__(self, window: Window) -> None:

		# Create components
		self.music_player = MusicPlayer()
		self.composer = Composer()
		self.controller = Controller(window, Settings.keybinds)
		self.judge = Judge()

		# Handle events
		self.register_events()
		self.push_handlers(self.music_player)
		self.push_handlers(self.composer)
		self.push_handlers(self.controller)
		self.push_handlers(self.judge)
		self.composer.push_handlers(on_new_note=self._on_new_note, on_passed_note=self._on_passed_note)
		self.controller.push_handlers(on_note_press=self._on_note_press)
		self.judge.push_handlers(on_hit=self._on_hit, on_miss=self._on_miss, on_blank_press=self._on_blank_press)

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

	def _on_hit(self, judgement: str, time: float, lane_num: int, note: float) -> None:
		self.judgements.append(judgement)
		self.timings.append(time - note)
		self.calculate_stats()
		
		self.dispatch_event('on_hit', judgement, time, lane_num, note)

	def _on_miss(self, lane_num: int, note: float) -> None:
		self.judgements.append('Miss')
		self.calculate_stats()

		self.dispatch_event('on_miss', lane_num, note)

	def _on_new_note(self, lane_num: int, note: float) -> None:
		self.dispatch_event('on_new_note', lane_num, note)

	def _on_passed_note(self, lane_num: int, note: float) -> None:
		self.dispatch_event('on_passed_note', lane_num, note)

	def _on_note_press(self, lane_num: int) -> None:
		self.dispatch_event('on_note_press', lane_num)

	def _on_blank_press(self, lane_num: int) -> None:
		self.dispatch_event('on_blank_press', lane_num)

	def update(self, dt: float) -> None:
		self.dispatch_event('on_update')

	def start(self) -> None:
		self.dispatch_event('on_start')
		pyglet.clock.schedule_interval(self.update, self.UPDATE_DT)

	def end(self) -> None:
		self.dispatch_event('on_end')
		pyglet.clock.unschedule(self.update)

	def resume(self) -> None:
		self.dispatch_event('on_resume')
		pyglet.clock.schedule_interval(self.update, self.UPDATE_DT)

	def pause(self) -> None:
		self.dispatch_event('on_pause')
		pyglet.clock.unschedule(self.update)
