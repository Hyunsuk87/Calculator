"""

Calculator Keypad View module.

This module handles keypad presentation

"""
import tkinter as tk
import customtkinter as ctk

class KeypadView:
    """Component dedicated only to the button grid and clicks."""

    # initialize keypad frame, grid weights, and calculator buttons.
    def __init__(self, parent, on_button_click) -> None:
        self.frame = tk.Frame(parent, bg = "#1e232d")
        self.on_button_click = on_button_click

        # Button layout definition: (Button Label, Row Index, Column Index)
        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("C", 3, 0), ("0", 3, 1), ("=", 3, 2), ("+", 3, 3),
        ]

        # configure rows and columns to expand equally when window resizes.
        for i in range(4):
            self.frame.rowconfigure(i, weight=1)
            self.frame.columnconfigure(i, weight = 1)

        # create and place buttons in grid layout
        for text, row, col in buttons:
            button_bg = "#f58e2e" if text in ["/", "*", "-", "+", "="] else "#2d384c"

            btn = ctk.CTkButton(
                self.frame,
                text=text, font=("Arial", 20, "bold"),width=60, height=60,
                corner_radius = 10,
                fg_color = button_bg,
                hover_color="#3e4a5d",
                text_color = "#ffffff",
                # capture the button's text at definition time using default argument in lambda
                command=lambda char=text: self.on_button_click(char)
            )
            # expand buttons to fill cell space
            btn.grid(row=row, column=col, sticky= "nsew", padx=3, pady=3)

    # delegate layout packing to the internal frame widget.
    def pack(self, **kwargs):
        self.frame.pack(**kwargs)