class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self._result = 0.0
    def add(self, a: float, b: float) -> float:
        self._result = a + b
        return self._result
    def subtract(self, a: float, b: float) -> float:
        self._result = a - b
        return self._result
    def multiply(self, a: float, b: float) -> float:
        self._result = a * b
        return self._result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Error: Division by zero is not allowed.")
        self._result = a / b
        return self._result
    def getResult(self) -> float:
        return self._result
    def clear(self) -> None:
        self._result = 0.0
        print("Calculator cleared. Result is 0.0")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, calculator : uses=None):
        self.calculator = calculator
        self.calculator : uses = calculator : uses
    def __init__(self) -> None:
        self._calculator = Calculator()
    def start(self) -> None:
        print("Welcome to the Command-Line Calculator!")
        while True:
            self.showMenu()
            choice = input("Enter your choice (0 to exit): ").strip()
            if choice == '0':
                print("Exiting calculator. Goodbye!")
                break
            elif choice == '6': # Mapped to clear operation
                self._calculator.clear()
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please try again.")
            print("-" * 30) # Separator for better readability between operations
    def showMenu(self) -> None:
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {self._calculator.getResult()}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("6. Clear Result")
        print("0. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        result = None
        operator_symbol = ""
        try:
            if choice == '1':
                result = self._calculator.add(num1, num2)
                operator_symbol = "+"
            elif choice == '2':
                result = self._calculator.subtract(num1, num2)
                operator_symbol = "-"
            elif choice == '3':
                result = self._calculator.multiply(num1, num2)
                operator_symbol = "*"
            elif choice == '4':
                result = self._calculator.divide(num1, num2)
                operator_symbol = "/"
            else:
                print("Invalid operation choice.")
                return
            if result is not None:
                print(f"\nResult: {num1} {operator_symbol} {num2} = {result}")
        except ValueError as e:
            print(f"Calculation Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

