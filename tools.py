from langchain.tools import tool

last_result = None

@tool
def calculator(a: float = None, b: float = None, operation: str = 'add') -> str:
    """
    Performs basic math operations.
    Valid values for 'operation' are:
    - 'add' or 'addition'
    - 'subtract' or 'subtraction'
    - 'multiply' or 'multiplication'
    - 'divide' or 'division'

    Special behavior:
    - If the user mentions "last result", "previous result", or similar,
      set use_last=True. In that case, 'a' will be ignored and the
      calculation will use the previously stored result.
    """
    global last_result

    if a is None and last_result is not None:
        a = last_result

    result = None

    if a is None or b is None:
        return "Please provide numbers."

    if operation == 'add':
        result = a + b
        last_result = result
        return f"The sum of {a} and {b} is {result}"
    elif operation == 'subtract':
        result = a - b
        last_result = result
        return f"The difference of {a} and {b} is {result}"
    elif operation == 'multiply':
        result = a * b
        last_result = result
        return f"The product of {a} and {b} is {result}"
    elif operation == 'divide':
        if b == 0:
            return "Error: Division by zero is not allowed"
        result = a / b
        last_result = result
        return f"The result of {a} divided by {b} is {result}"
    else:
        return "Unknown operation. Please choose add, subtract, multiply or divide"