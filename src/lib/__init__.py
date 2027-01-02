from __future__ import annotations

from .settings import Settings  # isort: skip
from .chart_info import ChartInfo  # isort: skip
from .visual_info import VisualInfo  # isort: skip
import functools

from pyglet_gamemaker.collision import Rect as _Rect

from . import components, judgement, resources, scenes

Rect = functools.partial(_Rect, dispatch=False, auto_collide=False)

__all__ = [
	'Settings',
	'ChartInfo',
	'VisualInfo',
	'judgement',
	'resources',
	'scenes',
	'components',
]
