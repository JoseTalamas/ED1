import tkinter as tk
from controller.checker_controller import CheckerController
from view.brace_checker_view import BraceCheckerView

if __name__ == "__main__":
    root = tk.Tk()

    
    view = BraceCheckerView(root)

    
    controller = CheckerController(view)

    
    view.set_controller(controller)

    root.mainloop()
