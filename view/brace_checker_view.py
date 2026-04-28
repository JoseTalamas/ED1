import tkinter as tk

class BraceCheckerView:
    def __init__(self, root):
        self.controller = None
        root.title("Validador de Paréntesis")

        self.label = tk.Label(root, text="Ingresa una expresión:")
        self.label.pack()

        self.text_entry = tk.Entry(root, width=65)
        self.text_entry.pack()

        self.check_button = tk.Button(root, text="Validar", command=self._on_validate)
        self.check_button.pack()

        self.result_label = tk.Label(root, text="", fg="blue")
        self.result_label.pack()

    def set_controller(self, controller):
        self.controller = controller

    def _on_validate(self):
        if self.controller:
            self.controller.check_text()

    def get_input_text(self):
        return self.text_entry.get()

    def display_result(self, message):
        self.result_label.config(text=message)
