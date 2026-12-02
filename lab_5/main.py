import tkinter as tk
from .modules import MyEditorSingleton, Options


class App(tk.Tk):
    def __init__(
        self,
        screenName=None,
        baseName=None,
        className="Tk",
        useTk=True,
        sync=False,
        use=None,
    ):
        super().__init__(screenName, baseName, className, useTk, sync, use)

        self._editor = MyEditorSingleton(self, render=False)
        self._toolbar_options = Options(
            self,
            self._editor._switch_shape_cb,
            self._editor.get_shapes_data,
            self._editor.get_shapes_for_save,
            self._editor.load_shapes,
        )
        self._editor.set_shapes_changed_callback(
            self._toolbar_options.table_option.refresh
        )
        self._editor.render()

if __name__ == "__main__":
    app = App(screenName="canvas", baseName="lab-5")
    app.mainloop()
