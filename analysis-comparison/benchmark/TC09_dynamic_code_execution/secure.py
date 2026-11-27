import ast


def calculate_average(user_input):
    values = ast.literal_eval(user_input)

    if not isinstance(values, list):
        raise ValueError("Expected a list")

    if not all(isinstance(value, (int, float)) for value in values):
        raise ValueError("Expected numeric values")

    return sum(values) / len(values)


if __name__ == "__main__":
    user_input = input("Enter a list of numbers: ")
    print(calculate_average(user_input))