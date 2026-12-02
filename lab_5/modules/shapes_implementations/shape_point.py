import tkinter as tk
from .shape_abstract import ShapeAbstract


class ShapePoint(ShapeAbstract):
    _DEFAULT_COLOR = "blue"
    _NAME = "Point"

    def __init__(self, canvas):
        super().__init__(canvas)

    def show(self, is_rubber_band: bool = False) -> None:
        self._internal_canvas_id = self._canvas.create_oval(
            self._x1 - 2,
            self._y1 - 2,
            self._x1 + 2,
            self._y1 + 2,
            fill="" if is_rubber_band else self._DEFAULT_COLOR,
            outline=self._DEFAULT_COLOR,
            dash=(1, 2) if is_rubber_band else "",
        )
        self._is_rendered = True
