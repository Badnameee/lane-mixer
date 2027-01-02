from __future__ import annotations

import functools

from pyglet_gamemaker.collision import Rect as _Rect

# Do quickly to allow for import
Rect = functools.partial(_Rect, dispatch=False, auto_collide=False)

from .settings import Settings  # isort: skip
from .chart_info import ChartInfo  # isort: skip
from .visual_info import VisualInfo  # isort: skip


from . import components, judgement, resources, scenes

__all__ = [
	'Settings',
	'ChartInfo',
	'VisualInfo',
	'judgement',
	'resources',
	'scenes',
	'components',
]
