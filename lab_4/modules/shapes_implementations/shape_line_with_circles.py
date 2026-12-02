from .shape_ellipse import ShapeEllipse
from .shape_line import ShapeLine


class ShapeLineWithCircles(ShapeLine, ShapeEllipse):
    _DEFAULT_COLOR = "black"
    _CIRCLE_RADIUS = 4
    _ELLIPSE_FILL = "white"

    def show(self, is_rubber_band: bool = False) -> None:
        x1, y1, x2, y2 = self._x1, self._y1, self._x2, self._y2

        ShapeLine.show(self, is_rubber_band)
        line_id = self._internal_canvas_id

        circle_ids = []
        for cx, cy in ((x1, y1), (x2, y2)):
            self._x1 = cx - self._CIRCLE_RADIUS
            self._y1 = cy - self._CIRCLE_RADIUS
            self._x2 = cx + self._CIRCLE_RADIUS
            self._y2 = cy + self._CIRCLE_RADIUS
            ShapeEllipse.show(self, is_rubber_band)
            circle_ids.append(self._internal_canvas_id)

        self._x1, self._y1, self._x2, self._y2 = x1, y1, x2, y2
        self._internal_canvas_ids = [line_id, *circle_ids]
        self._internal_canvas_id = line_id
        self._is_rendered = True
