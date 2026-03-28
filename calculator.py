# Function to calculate result for multiple numbers
def calculator(numbers, operator):
    result = numbers[0]  # Start with first number
    for num in numbers[1:]:
        if operator == '+':
            result += num
        elif operator == '-':
            result -= num
        elif operator == '*':
            result *= num
        elif operator == '/':
            if num == 0:
                return "Cannot divide by zero"
            result /= num
        elif operator == '%':
            if num == 0:
                return "Runtime error"
            result %= num
        elif operator == '**':
            result **= num
        elif operator == '//':
            if num == 0:
                return "Runtime error"
            result //= num
        else:
            return "Invalid operator"
    return result

# Memory initialization
# Stores the result of the previous calculation
last_result = None

# Main loop: repeat until user decides to exit
while True:
    # 1: Get numbers from user
    if last_result is not None:
        use_memory = input(f"Do you want to use last result ({last_result}) as first number? Y/N: ")
        if use_memory.lower() in ['y', 'yes']:
            numbers = [last_result]
        else:
            numbers = []
    else:
        numbers = []

    #2: Input multiple numbers
    while True:
        num_input = input("Enter a number (or type 'done' to finish): ")
        if num_input.lower() == 'done':
            if len(numbers) < 2:
                print("Please enter at least two numbers for calculation.")
                continue
            break
        try:
            numbers.append(float(num_input))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    #3: Input operator
    operator = input("Enter operator (+, -, *, /, %, //, **): ")

    #4: Perform calculation
    result = calculator(numbers, operator)
    print("Result:", result)

    # 5: Store result in memory
    last_result = result if isinstance(result, (int, float)) else None

    #6: Ask to continue or exit
    asking_user = input("Do you want to continue? yes(y) / no(n): ")
    if asking_user.lower() in ['y', 'yes']:
        continue
    else:
        break