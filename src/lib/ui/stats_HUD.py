from __future__ import annotations

from typing import TYPE_CHECKING

from pyglet_gamemaker.gui import Text

if TYPE_CHECKING:
	from ..scenes.level import Level


class StatsHUD:
	def __init__(self, scene: Level) -> None:
		self.scene = scene
		self.window = scene.window

		self.combo_meter = Text(
			'ComboMeter',
			'0',
			self.window.width / 2,
			self.window.height * 3 / 4,
			scene=scene,
			group=scene.HUD_group,
			anchor=('.5', '.5'),
			font_info=(None, 40),
		)
		self.acc_meter = Text(
			'AccMeter',
			'100%',
			self.window.width / 2,
			self.window.height * 1 / 2,
			scene=scene,
			group=scene.HUD_group,
			anchor=('.5', '.5'),
		)

	def reset(self) -> None:
		self.combo_meter.text = '0'
		self.acc_meter.text = '100%'

	def update(self, combo: int, acc: float) -> None:
		self.combo_meter.text = str(combo)
		self.acc_meter.text = f'{acc:.2f}%'
