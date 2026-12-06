# 🧮 Python & Tkinter Calculator

A simple calculator with a graphical user interface, built with Python 3 and Tkinter.
The project follows the **MVC pattern** (Model–View–Controller), cleanly separating calculation logic, presentation, and program flow.

## ✨ Features

- ➕ Basic arithmetic: addition, subtraction, multiplication, and division
- ⌨️ Operate the calculator using a 4×4 keypad (digits 0–9, `+ - * /`, `=`, and `C`)
- 🚫 Prevents leading zeros: entering another digit after a lone `0` replaces that `0`.
- Consecutive operators are replaced (e.g., `5+` → `5*` when `*` is pressed next)
- Continue calculations with the result: after `=`, entering a number starts a new calculation, while an operator continues from the result
- ⚠️ Error messages: `Error: Div by 0!` for division by zero and `Error!` for invalid expressions
- The display is read-only (`readonly`); input is accepted only through the buttons

## 📋 Requirements

- Python 3.8 or later
- Tkinter (included in the standard library; on some Linux distributions, it must be installed separately, e.g. `sudo apt install python3-tk`)
- The icon file **`Calculator_ico.png`** must be in the same directory from which the program is launched (it is loaded in `calculator_main_view.py`). The program will not start without this file.

No additional packages are required.

## 🚀 Getting Started

```bash
python main.py
```

## 📁 Project Structure

```
.
├── main.py                      # Entry point: creates the Model, View, and Controller
├── calculator_model.py          # Model: expression, calculation, and input rules
├── calculator_controller.py     # Controller: connects the buttons, Model, and display
├── calculator_main_view.py      # View: main window
├── calculator_display_view.py   # View: display field
├── calculator_keypad_view.py    # View: keypad
└── Calculator_ico.png           # Window icon (required)
```

## 🏗️ Architecture

| Layer | File(s) | Responsibility |
|---|---|---|
| **Model** | `calculator_model.py` | Stores the current expression, validates input, and calculates the result. It has no knowledge of the UI. |
| **View** | `calculator_main_view.py`, `calculator_display_view.py`, `calculator_keypad_view.py` | Displays the window, display, and buttons, and forwards clicks. Contains no calculation logic. |
| **Controller** | `calculator_controller.py` | Mediates between the View and Model. Connects the button callback and updates the display. |

### How a Button Press Works

```
Button click → KeypadView calls on_button_click(char)
             → Controller.handle_button_click(char)
             → Model.add_character(char), calculate(), or clear()
             → Controller calls DisplayView.set_text(...)
```

Example `5 + 3 =`: display `5` → `5+` → `5+3` → `8`.

## 🧩 Modules in Detail

### `calculator_model.py` – `CalculatorModel`

| Method | Description |
|---|---|
| `add_character(char)` | Appends a character to the expression. First calls `_prepare_new_input` and `_handle_operator_override`. |
| `calculate()` | Evaluates the expression with `eval()`, stores the result as the new expression, and returns it. Catches `ZeroDivisionError` and all other errors. |
| `clear()` | Resets the expression and status. |
| `get_expression()` | Returns the current expression. |
| `is_calculated()` | Indicates whether a calculation has just been completed. |
| `_prepare_new_input(char)` | After a calculation: a digit starts a new expression; an operator continues from the result. |
| `_handle_operator_override(char)` | Replaces an operator at the end of the expression, preventing two consecutive operators. |
| `_replace_leading_zero(char)` | For a digit when the current operand is a lone `0`, ignores another `0` or replaces the `0` with the digit; returns `True` if the input is consumed and `False` otherwise. |
| `_get_last_operand()` | Returns the part of the expression after the last operator in `self.OPERATORS`, or the whole expression if there is no operator. |

### `calculator_controller.py` – `CalculatorController`

- The constructor receives the Model and main view, then sets `keypad.on_button_click` to `handle_button_click`.
- `handle_button_click(char)` handles three cases: `C` (reset), `=` (calculate), and any other character (pass it to the Model and display the expression).
- `run()` starts the Tkinter event loop.

### `calculator_display_view.py` – `DisplayView`

A right-aligned `tk.Entry`. `set_text(text)` briefly unlocks the field, replaces the text, and locks it again (`readonly`).

### `calculator_keypad_view.py` – `KeypadView`

Creates the 16 buttons from a list of `(label, row, column)` tuples in the grid. With `lambda char=text: ...`, each button retains its own label.

### `calculator_main_view.py` – `CalculatorMainView`

Main window (320×420) with a title and icon. Combines `DisplayView` and `KeypadView`. The keypad callback is initially `None` and is set by the Controller.

### `main.py`

Creates `CalculatorModel`, `CalculatorMainView`, and `CalculatorController`, then starts the program.

## ⚠️ Known Limitations

- There is no decimal point, parentheses, or backspace key.
- Python's `eval()` does not allow leading zeros (e.g., `05`); button input prevents them.
- Using `eval()` is safe here because only digits and operators can be entered through the buttons. Free-form text input would require a dedicated parser.

## 💡 Possible Enhancements

- Use a dedicated expression parser instead of `eval()`
- Add a decimal point, parentheses, and backspace
- Handle leading zeros
- Add unit tests for the Model
- Support keyboard input in addition to the buttons
