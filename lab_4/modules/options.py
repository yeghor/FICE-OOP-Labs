import tkinter as tk

from .options_implementations import FileOption, RefOption, ShapeOption
from .shapes_implementations import SwitchShapeCb


class Options:
    def __init__(self, root: tk.Misc, switch_shape_cb: SwitchShapeCb):
        self.root = root

        root.title("My Program")
        root.geometry("650x420")

        self.menu_bar = tk.Menu(root)
        root.config(menu=self.menu_bar)

        self.toolbar = tk.Frame(root, bd=1, relief=tk.RAISED)
        self.toolbar.pack(side=tk.TOP, fill=tk.X)

        self.file_option = FileOption(root)
        self.ref_option = RefOption(root)
        self.shape_option = ShapeOption(root, switch_shape_cb)

        self.menu_bar.add_cascade(label="File", menu=self.file_option.menu)
        self.menu_bar.add_cascade(label="Help", menu=self.ref_option.menu)
        self.shape_option.render(self.toolbar)