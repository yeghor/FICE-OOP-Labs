from .shape_line import ShapeLine
from .shape_rect import ShapeRect
import numpy as np


class ShapeCubeFrame(ShapeLine, ShapeRect):
    _DEFAULT_COLOR = "black"

    def show(self) -> None:
        x1, y1, x2, y2 = self._x1, self._y1, self._x2, self._y2
        central_point = ((self._x1 + self._x2) // 2, (self._y1 + self._y2) // 2)

        border_distance_for_central_point = min(
            abs(min(self._x1, self._x2) - central_point[0]),
            abs(min(self._y1, self._y2) - central_point[1]),
        )

        spatial_rib_halflength = border_distance_for_central_point * 0.9

        central_spatial_rectangle = np.array(
            [
                central_point[0] - spatial_rib_halflength,
                central_point[1] + spatial_rib_halflength,
                central_point[0] + spatial_rib_halflength,
                central_point[1] - spatial_rib_halflength,
            ]
        )

        octant_rib_length = spatial_rib_halflength // 4

        front_spatial_rectangle = [
            coord - octant_rib_length if i % 2 == 0 else coord + octant_rib_length
            for i, coord in enumerate(central_spatial_rectangle)
        ]
        back_spatial_rectangle = [
            coord - octant_rib_length if i % 2 == 1 else coord + octant_rib_length
            for i, coord in enumerate(central_spatial_rectangle)
        ]

        connectivity_ribs = [
            (
                front_spatial_rectangle[0],
                front_spatial_rectangle[1],
                back_spatial_rectangle[0],
                back_spatial_rectangle[1],
            ),
            (
                front_spatial_rectangle[2],
                front_spatial_rectangle[1],
                back_spatial_rectangle[2],
                back_spatial_rectangle[1],
            ),
            (
                front_spatial_rectangle[2],
                front_spatial_rectangle[3],
                back_spatial_rectangle[2],
                back_spatial_rectangle[3],
            ),
            (
                front_spatial_rectangle[0],
                front_spatial_rectangle[3],
                back_spatial_rectangle[0],
                back_spatial_rectangle[3],
            ),
        ]

        canvas_ids = []

        for spatial_rectangle in (
            front_spatial_rectangle,
            back_spatial_rectangle,
        ):
            left, top, right, bottom = spatial_rectangle
            center_x = (left + right) / 2
            center_y = (top + bottom) / 2
            rx = abs(right - left) / 2
            ry = abs(bottom - top) / 2

            self._x1 = int(center_x)
            self._y1 = int(center_y)
            self._x2 = int(center_x + rx)
            self._y2 = int(center_y + ry)
            ShapeRect.show(self)
            canvas_ids.append(self._internal_canvas_id)

        for conn_rib in connectivity_ribs:
            self._x1, self._y1, self._x2, self._y2 = conn_rib
            ShapeLine.show(self)
            canvas_ids.append(self._internal_canvas_id)

        self._x1, self._y1, self._x2, self._y2 = x1, y1, x2, y2
        self._internal_canvas_ids = canvas_ids
        self._internal_canvas_id = canvas_ids[0] if canvas_ids else None
        self._is_rendered = True