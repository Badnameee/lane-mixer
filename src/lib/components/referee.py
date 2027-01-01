from __future__ import annotations

import itertools
from pathlib import Path
from typing import TYPE_CHECKING

import pyglet
from pyglet_gamemaker.event_dispatcher import EventDispatcher

from .. import Settings, SongInfo, judgement
from . import Composer, Controller, Judge, MusicPlayer

if TYPE_CHECKING:
	from pyglet_gamemaker import Window


class Referee(EventDispatcher):
	"""Component managing for all components regarding playing a chart.

	Also calculates statistics and stores judgements / error timings.

	Dispatches:
	- `.on_start()`
	- `.on_end()`
	- `.on_pause()`
	- `.on_start()`
	- `.on_update()`
	- + forwards all other events from other components
	"""

	#* CONSTS
	EVENT_TYPES: tuple[str, ...] = (
		'on_start',
		'on_end',
		'on_pause',
		'on_resume',
		'on_update',
	)
	EVENT_TYPES = EVENT_TYPES + tuple(
		event.removeprefix('_')
		for event in itertools.chain(
			Composer.EVENT_TYPES, Controller.EVENT_TYPES, Judge.EVENT_TYPES
		)
	)

	UPDATE_DT = 1 / 600

	#* Instance vars
	music_player: MusicPlayer
	composer: Composer
	controller: Controller
	judge: Judge

	judgements: list[judgement.Judgement]
	timings: list[float]
	acc: float
	combo: float
	max_combo: float

	def __init__(self, window: Window) -> None:
		"""Create a referee.

		Args:
			window (Window):
				The window this referee is a part of (used to get input)
		"""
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
		self.composer.push_handlers(self)
		self.controller.push_handlers(self)
		self.judge.push_handlers(self)

		# Create stats
		self.judgements = []
		self.timings = []
		self.acc = 100
		self.max_combo = self.combo = 0

	def load(self, song_name: str) -> None:
		"""Load the given song as the song/chart."""
		SongInfo.load_song(Path(f'{song_name}.mp3'))
		SongInfo.load_chart(Path(f'{song_name}.json'))

	def calculate_stats(self) -> None:
		"""Calculate stats needed during gameplay, taking the previous judgement achieved."""
		# Calc acc
		total_acc = 0
		for curr_judgement in self.judgements:
			total_acc += judgement.acc[curr_judgement]
		self.acc = total_acc / len(self.judgements)
		print(self.acc)

		# Calc combo
		if self.judgements:
			if judgement.combo[self.judgements[-1]]:
				self.combo += 1
				self.max_combo = max(self.max_combo, self.combo)
			else:
				self.combo = 0

	def _on_hit(
		self, judgement: judgement.Judgement, time: float, lane_num: int, note: float
	) -> None:
		self.judgements.append(judgement)
		self.timings.append(time - note)
		self.calculate_stats()

		self.dispatch_event('on_hit', judgement, time, lane_num, note)

	def _on_miss(self, lane_num: int, note: float) -> None:
		self.judgements.append(judgement.Judgement.MISS)
		self.calculate_stats()

		self.dispatch_event('on_miss', lane_num, note)

	def _on_note_enter(self, lane_num: int, note: float) -> None:
		self.dispatch_event('on_note_enter', lane_num, note)

	def _on_note_exit(self, lane_num: int, note: float) -> None:
		self.dispatch_event('on_note_exit', lane_num, note)

	def _on_note_visual_enter(self, lane_num: int, note: float) -> None:
		self.dispatch_event('on_note_visual_enter', lane_num, note)

	def _on_note_visual_exit(self, lane_num: int, note: float) -> None:
		self.dispatch_event('on_note_visual_exit', lane_num, note)

	def _on_note_press(self, lane_num: int) -> None:
		self.dispatch_event('on_note_press', lane_num)

	def _on_blank_press(self, lane_num: int) -> None:
		self.dispatch_event('on_blank_press', lane_num)

	def update(self, dt: float) -> None:  # noqa: D102
		self.dispatch_event('on_update')

	def start(self) -> None:  # noqa: D102
		self.dispatch_event('on_start')
		pyglet.clock.schedule_interval(self.update, self.UPDATE_DT)

	def end(self) -> None:  # noqa: D102
		pyglet.clock.unschedule(self.update)
		self.dispatch_event('on_end')

	def resume(self) -> None:  # noqa: D102
		self.dispatch_event('on_resume')
		pyglet.clock.schedule_interval(self.update, self.UPDATE_DT)

	def pause(self) -> None:  # noqa: D102
		self.dispatch_event('on_pause')
		pyglet.clock.unschedule(self.update)
