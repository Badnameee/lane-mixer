from __future__ import annotations

from collections import deque

from typing import TYPE_CHECKING  # isort: skip

from pyglet_gamemaker.event_dispatcher import EventDispatcher

from . import SongInfo, judgement

if TYPE_CHECKING:
	...


class Judge(EventDispatcher):
	EVENT_TYPES = '_on_hit', '_on_miss', '_on_blank_press'

	def __init__(self) -> None:
		self.note_queue = []

		SongInfo.push_handlers(self.on_chart_load)
		self.register_events()

	def on_start(self) -> None: ...
	def on_end(self) -> None: ...

	def on_note_press(self, lane_num: int) -> None:
		time = SongInfo.clock.time()

		# No notes, blank press
		if len(self.note_queue[lane_num]) == 0:
			self.dispatch_event('_on_blank_press', lane_num)
			return

		note = self.note_queue[lane_num].popleft()
		diff = abs(time - note)

		# Find judgement
		for curr_judgement in judgement.Judgement:
			if diff <= SongInfo.timing_window[curr_judgement]:
				self.dispatch_event('_on_hit', curr_judgement, time, lane_num, note)
				return

	def on_chart_load(self) -> None:
		self.note_queue = [deque() for _ in range(SongInfo.num_lanes)]

	def on_new_note(self, lane_num: int, note: float) -> None:
		self.note_queue[lane_num].append(note)

	def on_passed_note(self, lane_num: int, note: float) -> None:
		# Remove/miss note only if not pressed already
		if self.note_queue[lane_num] and self.note_queue[lane_num][0] == note:
			self.note_queue[lane_num].popleft()
			self.dispatch_event('_on_miss', lane_num, note)
