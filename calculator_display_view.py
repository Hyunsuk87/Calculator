"""

Calculator Display View module.

This module handles display presentation

"""
import tkinter as tk

class DisplayView:
    """
    Component dedicated only to the text display.
    Manages the entry widget to display calculator inputs and results.
    """

    # initialize the display component and entry widget.
    def __init__(self, parent):
        self.frame = tk.Frame(parent, bg = "#1e232d")

        self.entry = tk.Entry(
            self.frame,
            font=("Arial", 22),
            justify="right",
            bg = "#1e232d",
            fg = "#ffffff",
            readonlybackground="#1e232d"

        )
        self.entry.pack(fill="x", padx=10, pady=10)

    # update the text in the display entry widget.
    # temporarily enables normal state to modify text, then locks it back to readonly.
    def set_text(self, text: str) -> None:
        self.entry.config(state="normal")
        self.entry.delete(0, tk.END)
        self.entry.insert(0, text)
        self.entry.config(state="readonly")

    # delegate layout packing to the internal frame widget.
    def pack(self, **kwargs):
        self.frame.pack(**kwargs)