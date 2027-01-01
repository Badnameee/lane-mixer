from __future__ import annotations

from typing import TYPE_CHECKING

from pyglet_gamemaker.event_dispatcher import EventDispatcher

if TYPE_CHECKING:
	from pyglet_gamemaker import Window


class Controller(EventDispatcher):
	EVENT_TYPES = ('_on_note_press',)

	def __init__(self, window: Window, keybinds: list[int]) -> None:
		self.window = window
		self.keybinds = keybinds

		self.register_events()

	def on_start(self) -> None:
		self.window.push_handlers(self.on_key_press)

	def on_end(self) -> None:
		self.window.remove_handlers(self.on_key_press)

	def on_key_press(self, symbol: int, modifiers: int) -> bool:
		for lane_num, key in enumerate(self.keybinds):
			if symbol == key:
				self.dispatch_event('_on_note_press', lane_num)
				return True
		return False
