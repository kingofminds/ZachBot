import sys
from pkg.calculator import Calculator

def debug_evaluate(expression: str):
    calculator = Calculator()
    if not expression or expression.isspace():
        return None
    tokens = expression.strip().split()
    print(f"Tokens: {tokens}")
    return calculator._evaluate_infix(tokens)

def main():
    expression = "3 + 2 * 7"
    result = debug_evaluate(expression)
    print(f"Result: {result}")

if __name__ == "__main__":
    main()