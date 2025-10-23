import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        self.assertEqual(self.calculator.add(1.5, 2.5), 4.0)
        self.assertEqual(self.calculator.getResult(), 4.0)

    def test_add_large_negative_and_positive_float(self):
        self.assertEqual(self.calculator.add(-999999999.999, 1000000000.0), 0.001000001)
        self.assertEqual(self.calculator.getResult(), 0.001000001)

    def test_subtract_positive_floats(self):
        self.assertEqual(self.calculator.subtract(10.5, 5.2), 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_from_positive(self):
        self.assertEqual(self.calculator.subtract(7.8, -2.1), 9.9)
        self.assertEqual(self.calculator.getResult(), 9.9)

    def test_multiply_positive_floats(self):
        self.assertEqual(self.calculator.multiply(2.5, 4.0), 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative(self):
        self.assertEqual(self.calculator.multiply(2.5, -4.0), -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_valid_division(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_division(self):
        self.assertEqual(self.calculator.divide(-10.0, 2.0), -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Error: Division by zero is not allowed.")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear_result(self):
        captured_output = StringIO()
        self.calculator.add(5.0, 3.0)
        with patch('sys.stdout', new=captured_output):
            self.calculator.clear()
            self.assertEqual(captured_output.getvalue().strip(), "Calculator cleared. Result is 0.0")
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui._calculator = self.calculator

    @patch('builtins.input', side_effect=['1', '10.0', '5.0', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_operation_ui(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Result: 10.0 + 5.0 = 15.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '10.0', '5.0', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtract_operation_ui(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Result: 10.0 - 5.0 = 5.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '10.0', '5.0', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiply_operation_ui(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Result: 10.0 * 5.0 = 50.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_operation_ui(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Result: 10.0 / 2.0 = 5.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_by_zero_ui(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Calculation Error: Error: Division by zero is not allowed.", stdout.getvalue())

    @patch('builtins.input', side_effect=['6', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation_ui(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Calculator cleared. Result is 0.0", stdout.getvalue())

    @patch('builtins.input', side_effect=['invalid', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_choice_ui(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice. Please try again.", stdout.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '10.0', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input_ui(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout.getvalue())

    @patch('builtins.input', side_effect=['0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_exit_calculator(self, stdout, mock_input):
        self.ui.start()
        self.assertIn("Exiting calculator. Goodbye!", stdout.getvalue())

    def test_getNumberInput_valid(self):
        with patch('builtins.input', return_value='3.14'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 3.14)

    def test_getNumberInput_invalid(self):
        with patch('builtins.input', side_effect=['abc', '3.14']):
            with patch('sys.stdout', new_callable=StringIO) as stdout:
                result = self.ui.getNumberInput("Enter a number: ")
                self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout.getvalue())
                self.assertEqual(result, 3.14)

    def test_showMenu_output(self):
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.showMenu()
            menu_output = stdout.getvalue()
            self.assertIn("--- Calculator Menu ---", menu_output)
            self.assertIn("1. Add", menu_output)
            self.assertIn("2. Subtract", menu_output)
            self.assertIn("3. Multiply", menu_output)
            self.assertIn("4. Divide", menu_output)
            self.assertIn("6. Clear Result", menu_output)
            self.assertIn("0. Exit", menu_output)