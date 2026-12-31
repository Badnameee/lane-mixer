from typing import TYPE_CHECKING
from pyglet_gamemaker.event_dispatcher import EventDispatcher

if TYPE_CHECKING:
	from pyglet_gamemaker.window import Window
	from pyglet_gamemaker.types import EventHandler


class Controller(EventDispatcher):
	EVENT_TYPES = ('on_note_press',)

	def __init__(
		self, window: Window, keybinds: list[int], **kwargs: EventHandler
	) -> None:
		self.window = window
		self.keybinds = keybinds

		self.register_events()
		self.bind_events(**kwargs)

	def start(self) -> None:
		self.window.push_handlers(self.on_key_press)

	def on_key_press(self, symbol: int, modifiers: int) -> bool:
		for key_num, key in enumerate(self.keybinds):
			if symbol == key:
				self.dispatch_event('on_note_press', key_num, key)
				return True
		return False
