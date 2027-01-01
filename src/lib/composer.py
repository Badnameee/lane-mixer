from __future__ import annotations

from typing import TYPE_CHECKING  # isort: skip

from pyglet_gamemaker.event_dispatcher import EventDispatcher

from lib import judgement

from . import SongInfo

if TYPE_CHECKING:
	...


class Composer(EventDispatcher):
	EVENT_TYPES = ('_on_new_note', '_on_passed_note')

	def __init__(self) -> None:
		self.notes = []
		self.head_notes = []
		self.tail_notes = []

		self.register_events()
		SongInfo.push_handlers(on_chart_load=self.on_chart_load)

	def parse_notes(self) -> None:
		# Parse time by adding segments on each lane
		self.notes.clear()
		for lane in SongInfo.data['notes']:
			self.notes.append([])
			time = 0
			for note in lane:
				time += note * SongInfo.beat_length
				self.notes[-1].append(time)

	def on_update(self) -> None:
		time = SongInfo.clock.time()

		# Update for new notes
		for lane_num, curr_note in enumerate(self.head_notes):
			# No more notes in this lane
			if curr_note == -1:
				continue

			# If passed earliest time to press note
			if time >= self.notes[lane_num][curr_note] - SongInfo.timing_window[judgement.Judgement.MISS]:
				self.dispatch_event(
					'_on_new_note', lane_num, self.notes[lane_num][curr_note]
				)

				# Check if more notes
				if curr_note == len(self.notes[lane_num]) - 1:
					self.head_notes[lane_num] = -1
				else:
					self.head_notes[lane_num] += 1

		# Update for passing notes
		for lane_num, curr_note in enumerate(self.tail_notes):
			# No more notes in this lane
			if curr_note == -1:
				continue

			# If passed latest time to press note
			if time >= self.notes[lane_num][curr_note] + SongInfo.timing_window[judgement.Judgement.MISS]:
				self.dispatch_event(
					'_on_passed_note', lane_num, self.notes[lane_num][curr_note]
				)

				# Check if more notes
				if curr_note == len(self.notes[lane_num]) - 1:
					self.tail_notes[lane_num] = -1
				else:
					self.tail_notes[lane_num] += 1

	def on_start(self) -> None:
		self.head_notes = [0] * SongInfo.num_lanes
		self.tail_notes = [0] * SongInfo.num_lanes

	def on_end(self) -> None: ...

	def on_chart_load(self) -> None:
		self.parse_notes()
