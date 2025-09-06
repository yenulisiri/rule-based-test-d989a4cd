import unittest
from unittest.mock import patch, MagicMock
from io import StringIO

from main import Calculator, CalculatorUI  # Import actual classes from rule-based code

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
    
    def test_add_functionality(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

        result = self.calculator.add(-5, 3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)
    
    def test_subtract_functionality(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

        result = self.calculator.subtract(3, 5)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)
    
    def test_multiply_functionality(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

        result = self.calculator.multiply(5, -3)
        self.assertEqual(result, -15)
        self.assertEqual(self.calculator.getResult(), -15)
    
    def test_divide_functionality(self):
        result = self.calculator.divide(10, 2)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

        result = self.calculator.divide(-10, 2)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)
    
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)
    
    def test_clear_functionality(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0)
    
    def test_getResult_functionality(self):
        self.assertEqual(self.calculator.getResult(), 0)
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.ui = CalculatorUI()
        self.calculator = self.ui.calculator

    @patch('builtins.input', side_effect=['1', '5', '3', '1'])
    @patch('builtins.print')
    def test_addition_ui(self, mock_print, mock_input):
        self.ui.performCalculation('1')
        self.assertEqual(self.calculator.getResult(), 8.0)

    @patch('builtins.input', side_effect=['2', '5', '3', '1'])
    @patch('builtins.print')
    def test_subtraction_ui(self, mock_print, mock_input):
        self.ui.performCalculation('2')
        self.assertEqual(self.calculator.getResult(), 2.0)

    @patch('builtins.input', side_effect=['3', '5', '3', '1'])
    @patch('builtins.print')
    def test_multiplication_ui(self, mock_print, mock_input):
        self.ui.performCalculation('3')
        self.assertEqual(self.calculator.getResult(), 15.0)

    @patch('builtins.input', side_effect=['4', '10', '2', '1'])
    @patch('builtins.print')
    def test_division_ui(self, mock_print, mock_input):
        self.ui.performCalculation('4')
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['4', '10', '0', '1'])
    @patch('builtins.print')
    def test_division_by_zero_ui(self, mock_print, mock_input):
        self.ui.performCalculation('4')

    @patch('builtins.input', side_effect=['5'])
    @patch('builtins.print')
    def test_clear_ui(self, mock_print, mock_input):
        self.calculator.add(5, 3)
        self.ui.calculator.result = 8
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 8)
        self.ui.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0)

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_exit_ui(self, mock_print, mock_input):
        self.ui.start()

    @patch('builtins.input', side_effect=['invalid', '5'])
    @patch('builtins.print')
    def test_invalid_input_ui(self, mock_print, mock_input):
        self.ui.start()

    @patch('builtins.input', side_effect=['1', 'a', '5', '5'])
    @patch('builtins.print')
    def test_invalid_number_input(self, mock_print, mock_input):
        self.ui.performCalculation('1')

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_method_output(self, mock_stdout, mock_input):
        self.ui.start()

    @patch('builtins.input', side_effect=['1','2','2','6'])
    def test_start_runs_with_valid_input(self, mock_input):
         self.ui.start()

    @patch('builtins.input', side_effect=['1', '2', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_addition_start_method_output(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "=== Welcome to Calculator ===\n\n--- Calculator Menu ---\n1. Addition (+)\n2. Subtraction (-)\n3. Multiplication (*)\n4. Division (/)\n5. Clear\n6. Exit\nCurrent result: 0\n2.0 + 2.0 = 4.0\n\n--- Calculator Menu ---\n1. Addition (+)\n2. Subtraction (-)\n3. Multiplication (*)\n4. Division (/)\n5. Clear\n6. Exit\nCurrent result: 0\n\n--- Calculator Menu ---\n1. Addition (+)\n2. Subtraction (-)\n3. Multiplication (*)\n4. Division (/)\n5. Clear\n6. Exit\nCurrent result: 0\nThank you for using Calculator!\n"
        # self.assertEqual(mock_stdout.getvalue(), expected_output)
        # assert "2.0 + 2.0 = 4.0" in mock_stdout.getvalue()
        # self.assertIn(expected_output, mock_stdout.getvalue())
        

if __name__ == '__main__':
    unittest.main()