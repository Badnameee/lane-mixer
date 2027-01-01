from __future__ import annotations

from typing import TYPE_CHECKING  # isort: skip

from pyglet_gamemaker.event_dispatcher import EventDispatcher

from .. import Settings, SongInfo, judgement
from ..note import Note

if TYPE_CHECKING:
	from collections.abc import Callable


class Composer(EventDispatcher):
	"""Component responsible for create the notes from chart data and dispatching new/passed note events to the judge.

	Dispatches:
	- `_on_note_enter(note)`: When note enters pressable range
	- `_on_note_exit(note)`: When note exits pressable range
	- `_on_note_visual_enter(note)`: When note enters visiblility
	- `_on_note_visual_exit(note)`: When note exits invisiblility

	Handles:
	- `.on_start()`
	- `.on_end()`
	- `.on_update()`
	- `.on_chart_load()`
	"""

	#* CONSTS
	EVENT_TYPES = (
		'_on_note_enter',
		'_on_note_exit',
		'_on_note_visual_enter',
		'_on_note_visual_exit',
	)

	#* Instance vars
	notes: list[list[Note]]
	"""Holds notes for each lane, 2D array"""
	enter_note_nums: list[int]
	"""Holds indices pointing to the next note to enter pressable range"""
	exit_note_nums: list[int]
	"""Holds indices pointing to the next note to exit pressable range"""
	visual_enter_note_nums: list[int]
	"""Holds indices pointing to the next note to enter visibility"""
	visual_exit_note_nums: list[int]
	"""Holds indices pointing to the next note to exit visibility"""

	def __init__(self) -> None:
		"""Create a composer. Automatically binds to SongInfo."""
		self.notes = []
		self.enter_note_nums = []
		self.exit_note_nums = []
		self.visual_enter_note_nums = []
		self.visual_exit_note_nums = []

		self.register_events()
		SongInfo.push_handlers(on_chart_load=self.on_chart_load)

	def parse_notes(self) -> None:
		"""Parse notes from chart data."""
		# Parse time by adding segments on each lane
		self.notes.clear()
		for lane_num, lane in enumerate(SongInfo.data['notes']):
			self.notes.append([])
			time = 0
			for note_num, note in enumerate(lane):
				time += note * SongInfo.beat_length
				self.notes[-1].append(Note(lane_num, note_num, time))

		# Calculate timings for visuals
		self.visual_above = Settings.note_speed_const / Settings.note_speed_scale
		self.visual_below = self.visual_above / (
			(1 - Settings.judgement_bar_height_scale)
			/ Settings.judgement_bar_height_scale
		)

	def update_note_nums(
		self,
		time: float,
		note_nums: list[int],
		event_name: str,
		advance_note_num: Callable[[float, int, int], bool],
	) -> None:
		"""Update a note nums array based on a custom advance validation function.

		Args:
			time (float):
				Current time
			note_nums (list[int]):
				Note nums array
			event_name (str):
				Name of the event to dispatch on advancement
			advance_note_num (Callable[[float, int, int], bool]):
				Validation function
		"""
		for lane_num, curr_note in enumerate(note_nums):
			# If can advance
			while curr_note != -1 and advance_note_num(time, lane_num, curr_note):
				self.dispatch_event(
					event_name, self.notes[lane_num][curr_note]
				)

				# Check if more notes
				if curr_note == len(self.notes[lane_num]) - 1:
					note_nums[lane_num] = -1
				else:
					note_nums[lane_num] += 1

				curr_note = note_nums[lane_num]

	##### Used to validate if composer can advance to the next note for 4 different pointers 	#####

	def advance_enter_note_nums(  # noqa: D102
		self,
		time: float,
		lane_num: int,
		curr_note: int,
	) -> bool:
		return (
			time
			>= self.notes[lane_num][curr_note].time
			- SongInfo.timing_window[judgement.Judgement.MISS]
		)

	def advance_exit_note_nums(  # noqa: D102
		self,
		time: float,
		lane_num: int,
		curr_note: int,
	) -> bool:
		return time >= self.notes[lane_num][curr_note].time + SongInfo.timing_window[judgement.Judgement.MISS]  # fmt: skip

	def advance_visual_enter_note_nums(  # noqa: D102
		self,
		time: float,
		lane_num: int,
		curr_note: int,
	) -> bool:
		return time >= self.notes[lane_num][curr_note].time - self.visual_above

	def advance_visual_exit_note_nums(  # noqa: D102
		self,
		time: float,
		lane_num: int,
		curr_note: int,
	) -> bool:
		return time >= self.notes[lane_num][curr_note].time + self.visual_below

	##### End 																					#####

	def on_update(self) -> None:  # noqa: D102
		time = SongInfo.clock.time()
		self.update_note_nums(
			time,
			self.enter_note_nums,
			'_on_note_enter',
			self.advance_enter_note_nums,
		)
		self.update_note_nums(
			time,
			self.exit_note_nums,
			'_on_note_exit',
			self.advance_exit_note_nums,
		)
		self.update_note_nums(
			time,
			self.visual_enter_note_nums,
			'_on_note_visual_enter',
			self.advance_visual_enter_note_nums,
		)
		self.update_note_nums(
			time,
			self.visual_exit_note_nums,
			'_on_note_visual_exit',
			self.advance_visual_exit_note_nums,
		)

	def on_start(self) -> None:  # noqa: D102
		self.enter_note_nums = [0] * SongInfo.num_lanes
		self.exit_note_nums = [0] * SongInfo.num_lanes
		self.visual_enter_note_nums = [0] * SongInfo.num_lanes
		self.visual_exit_note_nums = [0] * SongInfo.num_lanes

	def on_end(self) -> None:  # noqa: D102
		self.notes.clear()
		self.enter_note_nums.clear()
		self.exit_note_nums.clear()
		self.visual_enter_note_nums.clear()
		self.visual_exit_note_nums.clear()

	def on_chart_load(self) -> None:  # noqa: D102
		self.parse_notes()
