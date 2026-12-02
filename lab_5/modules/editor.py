import tkinter as tk
from .shapes_implementations import (
    ShapeAbstract,
    ShapeFactory,
    ShapesData,
    ShapesFileData,
    ShapesKeys,
)
from typing import Callable, List
import threading

def singleton(factory):
    _instance: any
    _lock = threading.Lock()
    _is_initiated = False

    def wrapper(*args, **kwargs) -> MyEditor:
        nonlocal _instance
        nonlocal _is_initiated

        if _is_initiated is False:
            with _lock:
                if _is_initiated is False:
                    _instance = factory(*args, **kwargs)
                _is_initiated = True
        return _instance

    return wrapper


class MyEditor:
    _MAX_SHAPES = 113

    def __init__(self, root: tk.Misc, render: bool = False):
        self._root = root
        self._canvas = tk.Canvas(root, bg="white")

        self._canvas.bind("<ButtonPress>", self._mouse_start_drawing_cb)
        self._canvas.bind("<Motion>", self._mouse_drawing_cb)
        self._canvas.bind("<ButtonRelease>", self._mouse_stop_drawing_cb)

        self._is_drawing = False

        self._curr_shape_key: ShapesKeys | None = None
        self._curr_shape: ShapeAbstract | None = None
        self._shapes_stack: List[ShapeAbstract] = []

        # rubber path
        self._rubber_shape_canvas_internal_ids: list[int] = []
        self._on_shapes_changed: Callable[[], None] | None = None

        # coords
        self._x_start: int | None = None
        self._y_start: int | None = None

        if render:
            self.render()

    def __del__(self) -> None:
        del self._shapes_stack
        self._canvas.quit()

    @property
    def curr_shape(self) -> ShapesKeys | None:
        return self._curr_shape_key

    def get_shapes_data(self) -> ShapesData:
        shapes_data: ShapesData = {}
        used_names: set[str] = set()

        for shape in self._shapes_stack:
            if not shape.is_rendered:
                continue

            name = shape.name
            if name in used_names:
                suffix = 1
                unique_name = f"{name} {suffix}"
                while unique_name in used_names:
                    suffix += 1
                    unique_name = f"{name} {suffix}"
                name = unique_name

            used_names.add(name)
            shapes_data[name] = shape.position

        return shapes_data

    def set_shapes_changed_callback(self, callback: Callable[[], None]) -> None:
        self._on_shapes_changed = callback

    def get_shapes_for_save(self) -> ShapesFileData:
        return [
            {"type": shape.name, "coordinates": shape.coordinates}
            for shape in self._shapes_stack
            if shape.is_rendered
        ]

    def load_shapes(self, shapes_data: ShapesFileData) -> None:
        shape_keys: dict[str, ShapesKeys] = {
            "Rectangle": "RECTANGLE",
            "Point": "POINT",
            "Line": "LINE",
            "Ellipse": "ELLIPSE",
            "Line with circles": "LINE_WITH_CIRCLES",
            "Cube frame": "CUBE_FRAME",
        }
        loaded_shapes: List[ShapeAbstract] = []

        for shape_data in shapes_data:
            shape_key = shape_keys.get(shape_data["type"])
            if shape_key is None:
                raise ValueError(f"Unsupported shape type: {shape_data['type']}")

            shape = ShapeFactory().instantiate_shape(shape_key, self._canvas)
            x1, y1, x2, y2 = shape_data["coordinates"]
            shape.update_position(x1, x2, y1, y2)
            loaded_shapes.append(shape)

        self._canvas.delete("all")
        self._shapes_stack = loaded_shapes
        for shape in self._shapes_stack:
            shape.show()
        self._notify_shapes_changed()

    def render(self) -> None:
        self._canvas.pack(fill=tk.BOTH, expand=True)

    def _update_rubber_path(self, end_x: int, end_y: int) -> None:
        if self._curr_shape is None:
            return

        self._remove_rubber_path()
        self._reinstantiate_shape()
        self._curr_shape.update_position(
            self._x_start, end_x, self._y_start, end_y
        )
        existing_ids = set(self._canvas.find_all())
        self._curr_shape.show(is_rubber_band=True)
        self._rubber_shape_canvas_internal_ids = [
            item_id
            for item_id in self._canvas.find_all()
            if item_id not in existing_ids
        ]

    def _remove_rubber_path(self) -> None:
        for item_id in self._rubber_shape_canvas_internal_ids:
            self._canvas.delete(item_id)
        self._rubber_shape_canvas_internal_ids.clear()

    def _switch_shape_cb(self, key: ShapesKeys | None) -> None:
        if key is None:
            self._curr_shape_key = None
            self._curr_shape = None
            return

        self._curr_shape_key = key
        self._reinstantiate_shape()

    def _reinstantiate_shape(self) -> None:
        if self._curr_shape_key is not None:
            self._curr_shape = ShapeFactory().instantiate_shape(
                self._curr_shape_key, self._canvas
            )
            return

        self._curr_shape = None

    def _mouse_start_drawing_cb(self, event: tk.Event) -> None:
        self._x_start = event.x
        self._y_start = event.y

        self._is_drawing = True
        self._update_rubber_path(event.x, event.y)

    def _mouse_drawing_cb(self, event: tk.Event) -> None:
        if self._is_drawing:
            self._update_rubber_path(event.x, event.y)

    def _mouse_stop_drawing_cb(self, event: tk.Event) -> None:
        self._is_drawing = False

        self._remove_rubber_path()

        if self._curr_shape:
            if len(self._shapes_stack) < self._MAX_SHAPES:
                self._reinstantiate_shape()
                self._curr_shape.update_position(
                    self._x_start, event.x, self._y_start, event.y
                )
                self._curr_shape.show()
                self._shapes_stack.append(self._curr_shape)
                self._notify_shapes_changed()

            self._reinstantiate_shape()

        self._x_start = None
        self._y_start = None

    def _notify_shapes_changed(self) -> None:
        if self._on_shapes_changed is not None:
            self._on_shapes_changed()

    def undo(self) -> None:
        if len(self._shapes_stack) > 0:
            shape_to_undo = self._shapes_stack.pop()
            shape_to_undo.dispose()

            self._reinstantiate_shape()
            self._notify_shapes_changed()

MyEditorSingleton = singleton(MyEditor)
