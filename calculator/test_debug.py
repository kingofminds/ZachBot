import sys
from pkg.calculator import Calculator

calculator = Calculator()

# Test cases where left-to-right vs precedence matters
test_cases = [
    "3 + 2 * 7",
    "3 * 4 + 5",
    "2 * 3 - 8 / 2 + 5",
    "10 - 2 * 3",
    "4 + 5 * 2 - 1",
]

for expr in test_cases:
    result = calculator.evaluate(expr)
    print(f"{expr} = {result}")