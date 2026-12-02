import tkinter as tk
from tkinter import ttk
from typing import Callable

from .option import BaseOption
from ..shapes_implementations import ShapesDataCb


class TableWindow(tk.Toplevel):
    def __init__(
        self,
        root: tk.Misc,
        get_shapes_data_cb: ShapesDataCb,
        on_close: Callable[[], None],
    ):
        super().__init__(root)
        self._get_shapes_data_cb = get_shapes_data_cb
        self._on_close = on_close

        self.title("Table representation of the Editor")
        self.geometry("360x180")
        self.minsize(360, 180)
        self.resizable(False, False)
        self.transient(root)

        table_frame = ttk.Frame(self, padding=8)
        table_frame.pack(fill=tk.BOTH, expand=True)

        self._table = ttk.Treeview(
            table_frame,
            columns=("name", "value_1", "value_2"),
            show="headings",
        )
        self._table.heading("name", text="Shape Name")
        self._table.heading("value_1", text="X")
        self._table.heading("value_2", text="Y")
        self._table.column("name", anchor=tk.W, width=150)
        self._table.column("value_1", anchor=tk.CENTER, width=80)
        self._table.column("value_2", anchor=tk.CENTER, width=80)

        scrollbar = ttk.Scrollbar(
            table_frame, orient=tk.VERTICAL, command=self._table.yview
        )
        self._table.configure(yscrollcommand=scrollbar.set)
        self._table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.protocol("WM_DELETE_WINDOW", self.close)
        self.refresh()

    def refresh(self) -> None:
        for item_id in self._table.get_children():
            self._table.delete(item_id)

        for name, (x, y) in self._get_shapes_data_cb().items():
            self._table.insert("", tk.END, values=(name, x, y))

    def close(self) -> None:
        self._on_close()
        self.destroy()


class TableOption(BaseOption):
    _ICON_SIZE = 24

    def __init__(self, root: tk.Misc, get_shapes_data_cb: ShapesDataCb):
        super().__init__(root)
        self._get_shapes_data_cb = get_shapes_data_cb
        self._window: TableWindow | None = None
        self.button = self._create_button(None, self.open_window, "Table")

    def open_window(self) -> None:
        if self._window is not None and self._window.winfo_exists():
            self._window.refresh()
            self._window.lift()
            self._window.focus_set()
            return

        self._window = TableWindow(
            self._root, self._get_shapes_data_cb, self._clear_window
        )
        self._window.focus_set()

    def open_modal(self) -> None:
        self.open_window()

    def refresh(self) -> None:
        if self._window is not None and self._window.winfo_exists():
            self._window.refresh()

    def _clear_window(self) -> None:
        self._window = None

    def render(self, parent: tk.Misc | None = None) -> None:
        self._render_buttons([self.button], parent, (0, 0), 0)


DraftModalWindow = TableWindow
TableModalOption = TableOption
