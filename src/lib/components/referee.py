from __future__ import annotations

import itertools
from pathlib import Path
from typing import TYPE_CHECKING

import pyglet
from pyglet_gamemaker.event_dispatcher import EventDispatcher

from .. import ChartInfo, Settings, judgement
from . import Composer, Controller, Judge, MusicPlayer
from .ui import UI

if TYPE_CHECKING:
	from ..note import Note
	from ..scenes.level import Level


class Referee(EventDispatcher):
	"""Component managing for all components regarding playing a chart.

	Also calculates statistics and stores judgements / error timings.

	Dispatches:
	- `.on_start()`
	- `.on_end()`
	- `.on_pause()`
	- `.on_start()`
	- `.on_update()`
	- `.on_stats_change()`
	- + forwards all other events from other components
	"""

	#* CONSTS
	EVENT_TYPES: tuple[str, ...] = (
		'on_start',
		'on_end',
		'on_pause',
		'on_resume',
		'on_update',
		'on_stats_change',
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
	ui: UI

	judgements: list[judgement.Judgement]
	"""All judgements, used to calculate stats"""
	timings: list[float]
	"""All errors on note hits, used to calculate stats"""
	acc: float
	combo: int
	max_combo: int

	def __init__(self, scene: Level) -> None:
		"""Create a referee for the givel level."""
		# Create components
		self.music_player = MusicPlayer()
		self.composer = Composer()
		self.controller = Controller(scene.window, Settings.keybinds)
		self.judge = Judge()
		self.ui = UI(scene)

		# Handle events
		self.register_events()
		self.push_handlers(self.music_player)
		self.push_handlers(self.composer)
		self.push_handlers(self.controller)
		self.push_handlers(self.judge)
		self.push_handlers(self.ui)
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
		ChartInfo.load_song(Path(f'{song_name}.mp3'))
		ChartInfo.load_chart(Path(f'{song_name}.json'))

	def calculate_stats(self) -> None:
		"""Calculate stats needed during gameplay, taking the previous judgement achieved."""
		# Calc acc
		total_acc = 0
		for curr_judgement in self.judgements:
			total_acc += judgement.acc[curr_judgement]
		self.acc = total_acc / len(self.judgements)

		# Calc combo
		if self.judgements:
			if judgement.combo[self.judgements[-1]]:
				self.combo += 1
				self.max_combo = max(self.max_combo, self.combo)
			else:
				self.combo = 0

		self.dispatch_event('on_stats_change', self.combo, self.acc, self.judgements[-1])

	def _on_hit(
		self,
		judgement: judgement.Judgement,
		time: float,
		diff: float,
		note: Note,
	) -> None:
		self.judgements.append(judgement)
		self.timings.append(time)
		self.calculate_stats()

		self.dispatch_event('on_hit', judgement, time, diff, note)

	def _on_miss(self, note: Note) -> None:
		self.judgements.append(judgement.Judgement.MISS)
		self.calculate_stats()

		self.dispatch_event('on_miss', note)

	def _on_note_enter(self, note: Note) -> None:
		self.dispatch_event('on_note_enter', note)

	def _on_note_exit(self, note: Note) -> None:
		self.dispatch_event('on_note_exit', note)

	def _on_note_visual_enter(self, note: Note) -> None:
		self.dispatch_event('on_note_visual_enter', note)

	def _on_note_visual_exit(self, note: Note) -> None:
		self.dispatch_event('on_note_visual_exit', note)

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
		pyglet.clock.unschedule(self.update)
		self.dispatch_event('on_pause')
