import tkinter as tk
from .shape_abstract import ShapeAbstract


class ShapeEllipse(ShapeAbstract):
    _DEFAULT_COLOR = "yellow"

    def __init__(self, canvas):
        super().__init__(canvas)

    def show(self, is_rubber_band: bool = False) -> None:
        self._internal_canvas_id = self._canvas.create_oval(
            self._x1,
            self._y1,
            self._x2,
            self._y2,
            outline="black",
            fill=getattr(self, "_ELLIPSE_FILL", self._DEFAULT_COLOR),
            dash=(1, 2) if is_rubber_band else "",
        )
        self._is_rendered = True
