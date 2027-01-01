from __future__ import annotations

from typing import TYPE_CHECKING  # isort: skip

from pyglet_gamemaker.event_dispatcher import EventDispatcher

from lib import judgement

from . import SongInfo

if TYPE_CHECKING:
	...


class Composer(EventDispatcher):
	"""Component responsible for create the notes from chart data and dispatching new/passed note events to the judge.
	
	Dispatches:
	- `_on_note_enter(lane_num, note)`: When note enters pressable range
	- `_on_note_exit(lane_num, note)`: When note exits pressable range

	Handles:
	- `.on_start()`
	- `.on_end()`
	- `.on_update()`
	- `.on_chart_load()`
	"""

	#* CONSTS
	EVENT_TYPES = ('_on_note_enter', '_on_note_exit')

	#* Instance vars
	notes: list[list[float]]
	"""Holds notes for each lane, 2D array"""
	enter_note_nums: list[int]
	"""Holds indices pointing to the next note to enter pressable range"""
	exit_note_nums: list[int]
	"""Holds indices pointing to the next note to exit pressable range"""

	def __init__(self) -> None:
		"""Create a composer. Automatically binds to SongInfo."""
		self.notes = []
		self.enter_note_nums = []
		self.exit_note_nums = []

		self.register_events()
		SongInfo.push_handlers(on_chart_load=self.on_chart_load)

	def parse_notes(self) -> None:
		"""Parse notes from chart data."""
		# Parse time by adding segments on each lane
		self.notes.clear()
		for lane in SongInfo.data['notes']:
			self.notes.append([])
			time = 0
			for note in lane:
				time += note * SongInfo.beat_length
				self.notes[-1].append(time)

	def on_update(self) -> None:  # noqa: D102
		time = SongInfo.clock.time()

		# Update for new notes
		for lane_num, curr_note in enumerate(self.enter_note_nums):
			# No more notes in this lane
			if curr_note == -1:
				continue

			# If passed earliest time to press note
			if (
				time
				>= self.notes[lane_num][curr_note]
				- SongInfo.timing_window[judgement.Judgement.MISS]
			):
				self.dispatch_event(
					'_on_note_enter', lane_num, self.notes[lane_num][curr_note]
				)

				# Check if more notes
				if curr_note == len(self.notes[lane_num]) - 1:
					self.enter_note_nums[lane_num] = -1
				else:
					self.enter_note_nums[lane_num] += 1

		# Update for passing notes
		for lane_num, curr_note in enumerate(self.exit_note_nums):
			# No more notes in this lane
			if curr_note == -1:
				continue

			# If passed latest time to press note
			if (
				time
				>= self.notes[lane_num][curr_note]
				+ SongInfo.timing_window[judgement.Judgement.MISS]
			):
				self.dispatch_event(
					'_on_note_exit', lane_num, self.notes[lane_num][curr_note]
				)

				# Check if more notes
				if curr_note == len(self.notes[lane_num]) - 1:
					self.exit_note_nums[lane_num] = -1
				else:
					self.exit_note_nums[lane_num] += 1

	def on_start(self) -> None:  # noqa: D102
		self.enter_note_nums = [0] * SongInfo.num_lanes
		self.exit_note_nums = [0] * SongInfo.num_lanes

	def on_end(self) -> None:  # noqa: D102
		self.notes.clear()
		self.enter_note_nums.clear()
		self.exit_note_nums.clear()

	def on_chart_load(self) -> None:  # noqa: D102
		self.parse_notes()
