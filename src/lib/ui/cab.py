from __future__ import annotations

from typing import TYPE_CHECKING

from pyglet_gamemaker import colors

from .. import ChartInfo, Rect, Settings, VisualInfo

if TYPE_CHECKING:
	from ..scenes.level import Level


class Cab:
	"""A cabinet that the level is played on."""
	scene: Level
	lanes: list[CabLane]

	def __init__(self, scene: Level) -> None:
		"""Create a cabinet in the given scene."""
		self.ID = 'Cab'
		self.scene = scene
		self.window = scene.window

		self.num_lanes = 1
		self.lanes = []

		self.judgement_bar = Rect(
			'JudgementBar',
			self.window.width / 2,
			Settings.judgement_bar_height_scale * self.window.height,
			1,
			2,
			colors.GRAY,
			scene=scene,
			group=scene.judgement_bar_group,
			anchor=('.5', '.5'),
		)

	def reload(self, skin_change: bool = False) -> None:
		"""Reload the cab with updated ChartInfo values.
		
		Args:
			skin_change (bool, optional):
				If True, skin has changed. This forces a reload to spply skin changes.
				Defaults to False.
		"""
		# No lane change, do nothing
		if len(self.lanes) == ChartInfo.num_lanes and not skin_change:
			return

		# Fully recreate lanes, easy and allows for auto skin change
		self.lanes.clear()
		for lane_num in range(ChartInfo.num_lanes):
			lane = CabLane(self, lane_num, self.get_lane_x(lane_num), 0)
			self.lanes.append(lane)

		# Set width of bar
		self.judgement_bar.width = VisualInfo.note_width * ChartInfo.num_lanes

	def get_lane_x(self, lane_num: int) -> float:
		"""Get the x position of the given lane number."""
		return self.window.width / 2 + VisualInfo.note_width * (  # type: ignore[no-any-return]
			lane_num - ChartInfo.num_lanes / 2
		)


class CabLane:
	"""A single cab lane."""
	bg_color = (
		(255, 0, 0, 100),
		(0, 255, 0, 100),
		(0, 255, 255, 100),
		(0, 0, 255, 100),
	)

	def __init__(self, cab: Cab, lane_num: int, x: float, y: float) -> None:
		"""Create a cab lane.
		
		Args:
			cab (Cab):
				The cab the lane is in
			lane_num (int):
				The lane number
			x (float):
				X pos
			y (float):
				Y pos
		"""
		self.ID = f'Cab|Lane{lane_num}'
		self.cab = cab
		self.scene = cab.scene
		self.window = cab.scene.window

		self.lane_num = lane_num

		self.bg = Rect(
			f'{self.ID}|BG',
			x,
			y,
			VisualInfo.note_width,
			self.window.height,
			self.bg_color[lane_num],
			scene=self.scene,
			group=self.scene.cab_bg_group,
		)

		self.borders = []

		# Left border
		self.borders.append(
			Rect(
				f'{self.ID}|LeftBorder',
				x,
				y,
				1,
				self.window.height,
				colors.WHITE,
				scene=self.scene,
				group=self.scene.cab_lane_wall_group,
			)
		)

		# Right border
		self.borders.append(
			Rect(
				f'{self.ID}|RightBorder',
				x + VisualInfo.note_width - 1,
				y,
				1,
				self.window.height,
				colors.WHITE,
				scene=self.scene,
				group=self.scene.cab_lane_wall_group,
			)
		)
