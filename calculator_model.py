"""

Calculator Model module.

This module handles mathematical evaluations and input validation.

"""
import math as m

class CalculatorModel:
    """
    Business logic model for calculator operations
    Maintains formula state, processes user characters, and executes calculations.
    """

    OPERATORS = ["+", "-", "*", "/"]

    # initialize calculator model state.
    def __init__(self):
        # current formula string
        self.expression = ""
        # Flag indicating whether calculation just completed
        self._calculated = False

    # append a new character to the expression
    def add_character(self, char):
        self._prepare_new_input(char)
        
        if self._handle_operator_override(char):
            return

        if self._replace_leading_zero(char):
            return

        self.expression += str(char)

    # clear the current expression and reset state.
    def clear(self):
        self.expression = ""
        self._calculated = False

    # evaluate current expression and return result.
    def calculate(self):

        if not self.expression:
            return ""

        try:
            result = str(eval(self.expression))
            self.expression = result
            self._calculated = True
            return result
        except ZeroDivisionError:
            self.clear()
            return "Error: Div by 0!"
        except Exception:
            self.clear()
            return "Error!"

    # get current expression string
    def get_expression(self):
        return self.expression


    # check if calculation was just completed
    def is_calculated(self):
        return self._calculated

    # prepare state for new input following calculation
    def _prepare_new_input(self, char):
        # 1. If calculated was not performed, bypass without changes.
        if not self.is_calculated():
            return

        # 2. Clear expression only when entering a new number. (keeps result if entering an operator)
        if char not in self.OPERATORS:
            self.expression = ""

        # 3. turn off calculated flag since new input sequence has started.
        self._calculated = False

    # prevent operator duplication by replacing the trailing operator.
    def _handle_operator_override(self, char):
        if char in self.OPERATORS and self.expression:
            if self.expression[-1] in self.OPERATORS:
                # If trailing char is already in operator, replace it (e.g.: '5+' becomes '5*')
                self.expression = self.expression[:-1] + str(char)
                return True
        
        return False

    # prevent leading zeros by replacing a lone '0' with the new digit.
    def _replace_leading_zero(self, char):
        # only digits are relevant
        if not str(char).isdigit():
            return False

        current_number = self._get_last_operand()

        if current_number == "0":
            if str(char) == "0":
                # '0' + '0' -> keep as '0' (ignore input)
                return True
            # '0' + '5' -> replace '0' with '5'
            self.expression = self.expression[:-1] + str(char)
            return True
        return False

    # get the operand currently being typed (the part after the last operator)
    def _get_last_operand(self):
        for i in range(len(self.expression) - 1, -1, -1):
            if self.expression[i] in self.OPERATORS:
                return self.expression[i + 1:]
        return self.expression