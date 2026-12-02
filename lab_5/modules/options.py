import tkinter as tk

from .options_implementations import (
    FileOption,
    TableModalOption,
    RefOption,
    ShapeOption,
)
from .shapes_implementations import (
    LoadShapesCb,
    ShapesDataCb,
    ShapesFileDataCb,
    SwitchShapeCb,
)


class Options:
    def __init__(
        self,
        root: tk.Misc,
        switch_shape_cb: SwitchShapeCb,
        get_shapes_data_cb: ShapesDataCb,
        get_shapes_for_save_cb: ShapesFileDataCb,
        load_shapes_cb: LoadShapesCb,
    ):
        self.root = root

        root.title("My Program")
        root.geometry("650x420")

        self.menu_bar = tk.Menu(root)
        root.config(menu=self.menu_bar)

        self.toolbar = tk.Frame(root, bd=1, relief=tk.RAISED)
        self.toolbar.pack(side=tk.TOP, fill=tk.X)

        self.file_option = FileOption(
            root,
            get_shapes_for_save_cb,
            load_shapes_cb,
        )
        self.table_option = TableModalOption(root, get_shapes_data_cb)
        self.ref_option = RefOption(root)
        self.shape_options = ShapeOption(root, switch_shape_cb)

        self.menu_bar.add_cascade(label="File", menu=self.file_option.menu)
        self.file_option.menu.add_separator()
        self.file_option.menu.add_command(
            label="Table",
            command=self.table_option.open_modal,
        )
        self.menu_bar.add_cascade(label="Help", menu=self.ref_option.menu)
        self.shape_options.render(self.toolbar)
