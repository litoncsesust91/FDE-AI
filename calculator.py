def choose_method():
    try:
        print("Choose an operation:")
        print("+  Addition")
        print("-  Subtraction")
        print("*  Multiplication")
        print("/  Division")

        choice = input("Enter a symbol: ")
        if choice not in ['+', '-', '*', '/']:
            raise ValueError("Invalid choice. Please choose a valid operation.")
        return choice
    except ValueError as e:
        print(e)
        return choose_method()  # Prompt again for a valid choice   

def calculate(choice):
    chosen_method(choice)

def chosen_method(choice):
  try:
    value1 = input("Enter a number:")
    value2 = input("Enter another number:")
    if choice == '/':
        if int(value2) == 0:
            print("Cannot divide by zero.")
        else:
            print(f"The {choice} of {value1} and {value2} is {int(value1) / int(value2)}")
    else:
          print(f"The {choice} of {value1} and {value2} is {eval(f'int(value1) {choice} int(value2)')}")
  except ValueError:
    print("Please enter valid numbers.")
