# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers.",
      "The system shall perform subtraction of two floating-point numbers.",
      "The system shall perform multiplication of two floating-point numbers.",
      "The system shall perform division of two floating-point numbers.",
      "The system shall maintain the current calculation result.",
      "The system shall provide functionality to reset the calculator state.",
      "The system shall display a menu with available operations and current result.",
      "The system shall handle user menu selection and floating-point number input with validation.",
      "The system shall execute selected operations, get two numbers from user, and display results in 'num1 operator num2 = result' format.",
      "The system shall manage application startup, continuously display menu until exit selected, and handle graceful termination."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "Application shall not exceed 50MB of RAM.",
      "Application shall start within 3 seconds.",
      "System shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "System shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "System shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to main menu after each operation.",
      "Application shall follow object-oriented design principles.",
      "Business logic shall be separated from user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision.",
      "Platform: Cross-platform (Windows, macOS, Linux).",
      "Runtime: Python 3.x environment.",
      "Interface: Command-line terminal/console."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "aggregation",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start_application()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select_operation(choice)"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter first number:\")"
        },
        {
          "order": 5,
          "from": "User",
          "to": "CalculatorUI",
          "message": "provide_number(num1)"
        },
        {
          "order": 6,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter second number:\")"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "provide_number(num2)"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "perform_operation(choice, num1, num2)"
        },
        {
          "order": 9,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return_result(calculated_value)"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "display_calculation_result(formatted_string)"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "User"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Start Calculator",
            "alias": "UC_START"
          },
          {
            "name": "Perform Addition",
            "alias": "UC_ADD"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC_SUB"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC_MUL"
          },
          {
            "name": "Perform Division",
            "alias": "UC_DIV"
          },
          {
            "name": "Clear Calculation Result",
            "alias": "UC_CLR"
          },
          {
            "name": "Exit Calculator",
            "alias": "UC_EXIT"
          }
        ]
      },
      "associations": [
        {
          "from": "User",
          "to": "UC_START"
        },
        {
          "from": "User",
          "to": "UC_ADD"
        },
        {
          "from": "User",
          "to": "UC_SUB"
        },
        {
          "from": "User",
          "to": "UC_MUL"
        },
        {
          "from": "User",
          "to": "UC_DIV"
        },
        {
          "from": "User",
          "to": "UC_CLR"
        },
        {
          "from": "User",
          "to": "UC_EXIT"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-7c5ef0c0/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-7c5ef0c0/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
