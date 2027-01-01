from __future__ import annotations

from collections import deque

from typing import TYPE_CHECKING  # isort: skip

from pyglet_gamemaker.event_dispatcher import EventDispatcher

from .. import SongInfo, judgement

if TYPE_CHECKING:
	...


class Judge(EventDispatcher):
	"""Component responsible for calculating judgements.

	Dispatches:
	- `._on_hit(curr_judgement, time, lane_num, note)`: When a note is hit
		- time is the moment it was hit and note contains time on the note
	- `._on_miss(lane_num, note)`: When a note is not pressed
	- `._on_blank_press(lane_num)`: When a press pressed nothing

	Handles:
	- `.on_start()`
	- `.on_end()`
	- `.on_note_press()`
	- `.on_note_enter()`
	- `.on_note_exit()`
	"""

	EVENT_TYPES = '_on_hit', '_on_miss', '_on_blank_press'

	note_queue: list[deque[float]]
	"""Holds queue of notes in each lane that are in pressable range, 2D array"""

	def __init__(self) -> None:
		"""Create a judge."""
		self.note_queue = []

		self.register_events()

	def on_start(self) -> None:  # noqa: D102
		self.note_queue = [deque() for _ in range(SongInfo.num_lanes)]

	def on_end(self) -> None:  # noqa: D102
		self.note_queue.clear()

	def on_note_press(self, lane_num: int) -> None:  # noqa: D102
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

	def on_note_enter(self, lane_num: int, note: float) -> None:  # noqa: D102
		self.note_queue[lane_num].append(note)

	def on_note_exit(self, lane_num: int, note: float) -> None:  # noqa: D102
		# Remove/miss note only if not pressed already
		if self.note_queue[lane_num] and self.note_queue[lane_num][0] == note:
			self.note_queue[lane_num].popleft()
			self.dispatch_event('_on_miss', lane_num, note)
