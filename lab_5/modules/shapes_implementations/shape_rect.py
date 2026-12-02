import tkinter as tk
from .shape_abstract import ShapeAbstract


class ShapeRect(ShapeAbstract):
    _DEFAULT_COLOR = None
    _NAME = "Rectangle"

    def __init__(self, canvas):
        super().__init__(canvas)

    def show(self, is_rubber_band: bool = False) -> None:
        self._internal_canvas_id = self._canvas.create_rectangle(
            min(self._x1, self._x2),
            min(self._y1, self._y2),
            max(self._x1, self._x2),
            max(self._y1, self._y2),
            outline=self._DEFAULT_COLOR,
            dash=(1, 2) if is_rubber_band else "",
        )
        self._is_rendered = True
