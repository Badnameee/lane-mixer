from __future__ import annotations

from typing import TYPE_CHECKING

from pyglet_gamemaker.event_dispatcher import EventDispatcher

if TYPE_CHECKING:
	from pyglet_gamemaker.types import EventHandler

	from .referee import Referee


class Controller(EventDispatcher):
	EVENT_TYPES = ('on_note_press',)

	def __init__(
		self, referee: Referee, keybinds: list[int], **kwargs: EventHandler
	) -> None:
		self.referee = referee
		self.keybinds = keybinds

		self.register_events()
		self.bind_events(**kwargs)

	def on_start(self) -> None:
		self.referee.push_handlers(self.on_key_press)

	def on_end(self) -> None:
		self.referee.remove(self.on_key_press)

	def on_key_press(self, symbol: int, modifiers: int) -> bool:
		for key_num, key in enumerate(self.keybinds):
			if symbol == key:
				self.dispatch_event('on_note_press', key_num, key)
				return True
		return False
