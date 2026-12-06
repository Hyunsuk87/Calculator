from calculator_main_view import CalculatorMainView
from calculator_model import CalculatorModel
from calculator_controller import CalculatorController

def main():
    model = CalculatorModel()
    view = CalculatorMainView()
    controller = CalculatorController(model, view)

    controller.run()


if __name__ == "__main__":
    main()
