from __future__ import annotations

from .settings import Settings  # isort: skip
from .song_info import SongInfo  # isort: skip
import functools

from pyglet_gamemaker.collision import Rect as _Rect

from . import components, judgement, resources, scenes

Rect = functools.partial(_Rect, dispatch=False, auto_collide=False)

__all__ = [
	'Settings',
	'SongInfo',
	'judgement',
	'resources',
	'scenes',
	'components',
]
