"""

Calculator Controller Module

This module bridges the Modul and the Views, handling business flow.

"""

from calculator_model import CalculatorModel
from calculator_display_view import DisplayView
from calculator_keypad_view import KeypadView
from calculator_main_view import CalculatorMainView

class CalculatorController:
    """
    Controller class for the calculator application
    Processes user button inputs, modifies the Model, and updates the DisplayView.
    """

    # Initialize the controller and bind user inputs
    def __init__(self,  model : CalculatorModel, view : CalculatorMainView) -> None:
        self.model = model
        self.view = view
        self.display = view.display
        self.keypad = view.keypad

        # Connect the keypad click handler to the controller's method
        self.keypad.on_button_click = self.handle_button_click

    # Handle keypad button clicks, delegate to Model, and update DisplayView
    def handle_button_click(self, char: str) -> None:
        if char == "C":
            # Clear input and reset display
            self.model.clear()
            self.display.set_text("")
        elif char == "=":
            # perform calculation and show result
            result = self.model.calculate()
            self.display.set_text(result)
        else:
            # append input character and update current expression
            self.model.add_character(char)
            self.display.set_text(self.model.get_expression())


    def run(self):
        self.view.run()