
import ast
import math
import operator

operations = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow
}


def calculate(node):

    if isinstance(node, ast.Expression):
        return calculate(node.body)

    if isinstance(node, ast.Constant):
        if type(node.value) not in (int, float):
            raise ValueError("Only numbers are allowed.")
        return node.value

    if isinstance(node, ast.UnaryOp):
        value = calculate(node.operand)

        if isinstance(node.op, ast.UAdd):
            return value

        if isinstance(node.op, ast.USub):
            return -value

        raise ValueError("Invalid operation.")

    if isinstance(node, ast.BinOp):
        left = calculate(node.left)
        right = calculate(node.right)

        operation = operations.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported operator.")

        if isinstance(node.op, ast.Pow) and abs(right) > 1000:
            raise ValueError("Power value is too large.")

        if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)):
            if right == 0:
                raise ZeroDivisionError("Cannot divide by zero.")

        return operation(left, right)

    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Invalid function.")

        if node.func.id == "sqrt" and len(node.args) == 1:
            value = calculate(node.args[0])

            if value < 0:
                raise ValueError("Square root of a negative number is not supported.")

            return math.sqrt(value)

        raise ValueError("Unsupported function.")

    raise ValueError("Invalid calculation.")


def main():

    print("=" * 40)
    print("       SCIENTIFIC CALCULATOR")
    print("=" * 40)
    print("Use +, -, *, /, //, %, ** and sqrt()")
    print("Type 'exit' to close the calculator.")

    while True:

        expression = input("\nEnter calculation: ").strip()

        if expression.lower() == "exit":
            print("Thank you for using the calculator!")
            break

        try:
            tree = ast.parse(expression, mode="eval")
            result = calculate(tree)

            if isinstance(result, float) and not math.isfinite(result):
                raise OverflowError("Result is too large.")

            print("Result:", result)

        except (ValueError, SyntaxError, TypeError,
                ZeroDivisionError, OverflowError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
