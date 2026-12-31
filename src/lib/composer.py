from __future__ import annotations

from typing import TYPE_CHECKING

from pyglet_gamemaker.event_dispatcher import EventDispatcher

from . import SongInfo

if TYPE_CHECKING:
	from pyglet_gamemaker.types import EventHandler


class Composer(EventDispatcher):
	EVENT_TYPES = ('on_new_note',)

	def __init__(self, **kwargs: EventHandler) -> None:

		self.notes = []
		self.curr_notes = []

		# Add events
		SongInfo.bind_events(on_chart_load=self.on_chart_load)
		self.register_events()
		self.bind_events(**kwargs)

	def parse_notes(self) -> None:
		# Parse time by adding segments on each lane
		self.notes.clear()
		for lane in SongInfo.data['notes']:
			self.notes.append([])
			time = 0
			for note in lane:
				time += note * SongInfo.beat_length
				self.notes[-1].append(time)

	def update(self) -> None:
		time = SongInfo.clock.time()
		for lane_num, curr_note in enumerate(self.curr_notes):
			# No more notes in this lane for this chart
			if curr_note == -1:
				continue

			# If passed earliest time to press note
			if time >= self.notes[lane_num][curr_note] - SongInfo.timing_window:
				self.dispatch_event('on_new_note', lane_num, self.notes[lane_num][curr_note])

				# Check if more notes
				if curr_note == len(self.notes[lane_num]) - 1:
					self.curr_notes[lane_num] = -1
				else:
					self.curr_notes[lane_num] += 1

	def on_start(self) -> None:
		self.curr_notes = [0] * SongInfo.num_lanes
		print(self.notes, self.curr_notes)

	def on_end(self) -> None: ...

	def on_chart_load(self) -> None:
		self.parse_notes()
