"""

Calculator Main View module.

This module manages the main window and integrates DisplayView and KeypadView.

"""

import tkinter as tk
from calculator_display_view import DisplayView
from calculator_keypad_view import KeypadView

class CalculatorMainView:
    """
    Main application window view
    Assembles GUI layout and hosts the display and keypad components
    """

    def __init__(self):
        # create GUI-window
        self.root = tk.Tk()
        self.root.title("My Calc")
        self.root.geometry("320x420")
        self.root.configure(bg="#1e232d")

        # set title bar icon
        icon_img = tk.PhotoImage(file = "Calculator_ico.png")

        # False : Apply only to this main window
        # True : Apply to all upcoming sub-windows
        self.root.iconphoto(False, icon_img)

        # create and layout the Display component
        self.display = DisplayView(parent = self.root)
        self.display.pack(fill="x")

        # create and layout the Keypad component
        # The button callback is initially set to None and will be connected by the Controller
        self.keypad = KeypadView(
            parent = self.root,
            on_button_click = None
        )
        self.keypad.pack(fill="both", expand=True, padx=10, pady=10)

    # start the Tkinter GUI main event loop
    def run(self):
        self.root.mainloop()