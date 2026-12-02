import json
import tkinter as tk
from tkinter import filedialog, messagebox

from .option import BaseDropdownOptions
from ..shapes_implementations import LoadShapesCb, ShapesFileData, ShapesFileDataCb


class FileOption(BaseDropdownOptions):
    _ICON_SIZE = 24

    def __init__(
        self,
        root: tk.Misc,
        get_shapes_for_save_cb: ShapesFileDataCb,
        load_shapes_cb: LoadShapesCb,
    ):
        super().__init__(
            root,
            {
                "Load": lambda _: self.load_file(),
                "Save": lambda _: self.save_file(),
                "Close": lambda _: root.destroy(),
            },
            ["Load", "Save", "Close"],
        )
        self._get_shapes_for_save_cb = get_shapes_for_save_cb
        self._load_shapes_cb = load_shapes_cb
        self.button = self._create_button(
            None,
            lambda: self._menu.post(root.winfo_rootx() + 10, root.winfo_rooty() + 30),
            "File",
        )

    def render(self, parent: tk.Misc | None = None) -> None:
        self._render_buttons([self.button], parent, (0, 0), 0)

    def open_file(self, *args, **kwargs):
        return None

    def load_file(self) -> None:
        file_path = filedialog.askopenfilename(
            parent=self._root,
            title="Load drawing",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
        )
        if not file_path:
            return

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                drawing = json.load(file)

            if not isinstance(drawing, dict) or not isinstance(
                drawing.get("shapes"), list
            ):
                raise ValueError("The file must contain a 'shapes' list.")

            shapes: ShapesFileData = []
            for index, shape in enumerate(drawing["shapes"], start=1):
                if not isinstance(shape, dict):
                    raise ValueError(f"Shape {index} must be an object.")

                shape_type = shape.get("type")
                coordinates = shape.get("coordinates")
                if not isinstance(shape_type, str):
                    raise ValueError(f"Shape {index} must have a string type.")
                if (
                    not isinstance(coordinates, list)
                    or len(coordinates) != 4
                    or any(
                        isinstance(value, bool) or not isinstance(value, int)
                        for value in coordinates
                    )
                ):
                    raise ValueError(
                        f"Shape {index} must have four integer coordinates."
                    )

                shapes.append(
                    {
                        "type": shape_type,
                        "coordinates": (
                            coordinates[0],
                            coordinates[1],
                            coordinates[2],
                            coordinates[3],
                        ),
                    }
                )

            self._load_shapes_cb(shapes)
        except (OSError, json.JSONDecodeError, ValueError) as error:
            messagebox.showerror(
                "Load failed",
                f"Could not load the drawing:\n{error}",
                parent=self._root,
            )

    def save_file(self) -> None:
        file_path = filedialog.asksaveasfilename(
            parent=self._root,
            title="Save drawing",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
        )
        if not file_path:
            return

        try:
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(
                    {"shapes": self._get_shapes_for_save_cb()},
                    file,
                    indent=2,
                )
                file.write("\n")
        except OSError as error:
            messagebox.showerror(
                "Save failed",
                f"Could not save the drawing:\n{error}",
                parent=self._root,
            )
