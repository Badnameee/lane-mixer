from __future__ import annotations

from typing import TYPE_CHECKING

from lib import judgement

from ..ui.cab import Cab
from ..ui.stats_hud import StatsHUD

if TYPE_CHECKING:
	from ..scenes.level import Level


class UI:
	"""Component resposible for updating/displaying UI while playing a chart."""

	#* Instance vars
	scene: Level
	cab: Cab
	stats_hud: StatsHUD

	def __init__(self, scene: Level) -> None:
		"""Create a UI component."""
		self.scene = scene

		self.cab = Cab(scene)
		self.stats_hud = StatsHUD(scene)

	def on_stats_change(self, combo: int, acc: float, last_judgement: judgement.Judgement) -> None:  # noqa: D102
		self.stats_hud.update(combo, acc, last_judgement)

	def on_start(self) -> None:  # noqa: D102
		self.cab.reload()
		self.stats_hud.reset()
