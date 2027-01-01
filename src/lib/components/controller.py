from __future__ import annotations

from typing import TYPE_CHECKING

from pyglet_gamemaker.event_dispatcher import EventDispatcher

if TYPE_CHECKING:
	from pyglet_gamemaker import Window


class Controller(EventDispatcher):
	"""Component responsible for handling key presses during play.
	
	Dispatches:
	- `._on_note_press(lane_num)`: When a note corresponding to a lane number is pressed
	
	Handles:
	- `.on_start()`
	- `.on_end()`
	- `.on_song_load()`
	"""

	#* CONSTS
	EVENT_TYPES = ('_on_note_press',)

	#* Instance vars
	window: Window
	keybinds: list[int]

	def __init__(self, window: Window, keybinds: list[int]) -> None:
		"""Create a controller.
		
		Args:
			window (Window):
				The window (used to bind input event)
			keybinds (list[int]):
				The keybinds to use, ordered by lane
		"""
		self.window = window
		self.keybinds = keybinds

		self.register_events()

	def on_start(self) -> None:  # noqa: D102
		self.window.push_handlers(self.on_key_press)

	def on_end(self) -> None:  # noqa: D102
		self.window.remove_handlers(self.on_key_press)

	def on_key_press(self, symbol: int, modifiers: int) -> bool:  # noqa: D102
		for lane_num, key in enumerate(self.keybinds):
			if symbol == key:
				self.dispatch_event('_on_note_press', lane_num)
				return True
		return False
