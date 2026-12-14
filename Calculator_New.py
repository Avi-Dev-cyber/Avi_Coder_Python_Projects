def calculator():
    print("Simple Python Calculator")
    print("Operations: + (add), - (subtract), * (multiply), / (divide)")
    print("Type 'q' at any time to quit.\n")

    while True:
        num1_input = input("Enter first number: ").strip()
        if num1_input.lower() == "q":
            print("Goodbye!")
            break

        op = input("Enter operator (+, -, *, /): ").strip()
        if op.lower() == "q":
            print("Goodbye!")
            break

        num2_input = input("Enter second number: ").strip()
        if num2_input.lower() == "q":
            print("Goodbye!")
            break

        try:
            num1 = float(num1_input)
            num2 = float(num2_input)

            if op == "+":
                result = num1 + num2
            elif op == "-":
                result = num1 - num2
            elif op == "*":
                result = num1 * num2
            elif op == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero.\n")
                    continue
                result = num1 / num2
            else:
                print("Error: Invalid operator. Please use +, -, *, or /.\n")
                continue

            # Format cleanly (e.g., 4.0 -> 4, while keeping decimals when needed)
            formatted_result = int(result) if result.is_integer() else result
            print(f"Result: {formatted_result}\n")

        except ValueError:
            print("Error: Please enter valid numbers.\n")


if __name__ == "__main__":
    calculator()

