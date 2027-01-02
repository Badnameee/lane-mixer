from __future__ import annotations

from typing import TYPE_CHECKING

import pyglet
from pyglet_gamemaker.gui import Text

from lib import judgement

from .. import Settings

if TYPE_CHECKING:
	from pyglet_gamemaker import Window

	from ..scenes.level import Level


class StatsHUD:
	"""The HUD during play."""

	#* Instance vars
	scene: Level
	window: Window
	combo_meter: Text
	acc_meter: Text

	def __init__(self, scene: Level) -> None:
		"""Create a stats hud on the given scene."""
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

		self.last_judgement = Text(
			'LastJudgement',
			'',
			self.window.width / 2,
			self.window.height * 1 / 3,
			scene=scene,
			group=scene.HUD_group,
			anchor=('.5', '.5'),
			font_info=(None, None, 'bold'),
		)

	def reset(self) -> None:
		"""Reset the HUD."""
		self.combo_meter.text = '0'
		self.acc_meter.text = '100%'
		self.last_judgement.text = ''

	def update(
		self, combo: int, acc: float, last_judgement: judgement.Judgement
	) -> None:
		"""Update the HUD with updated values."""
		self.combo_meter.text = str(combo)
		self.acc_meter.text = f'{acc:.2f}%'

		self.last_judgement.color = (*Settings.judgement_color[last_judgement.name], 0)
		self.last_judgement.text = last_judgement.name
		self.last_judgement.scale = Settings.judgement_scale[last_judgement.name]
		pyglet.clock.unschedule(self.fade_in_last_judgement)
		pyglet.clock.unschedule(self.start_fade_out_last_judgement)
		pyglet.clock.unschedule(self.fade_out_last_judgement)
		pyglet.clock.schedule_interval_soft(
			self.fade_in_last_judgement, Settings.judgement_fade_in_length / 255
		)
		pyglet.clock.schedule_once(
			self.start_fade_out_last_judgement, Settings.judgement_display_length
		)

	def fade_in_last_judgement(self, dt: float) -> None:
		"""Perform 1 tick of fade in for the last judgement display."""
		self.last_judgement.opacity += 1
		if self.last_judgement.opacity == 255:
			pyglet.clock.unschedule(self.fade_in_last_judgement)

	def fade_out_last_judgement(self, dt: float) -> None:
		"""Perform 1 tick of fade out for the last judgement display."""
		self.last_judgement.opacity -= 1
		if self.last_judgement.opacity == 0:
			pyglet.clock.unschedule(self.fade_out_last_judgement)

	def start_fade_out_last_judgement(self, dt: float) -> None:
		"""Schedule fade out ticks for the last judgement display."""
		pyglet.clock.schedule_interval_soft(
			self.fade_out_last_judgement, Settings.judgement_fade_out_length / 255
		)
