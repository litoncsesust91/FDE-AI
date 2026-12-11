def choose_method():
    print("Choose an operation:")
    print("+  Addition")
    print("-  Subtraction")
    print("*  Multiplication")
    print("/  Division")

    choice = input("Enter a symbol: ")
    return choice

def addition():
  try:
    value1 = input("Enter a number:")
    value2 = input("Enter another number:")
    print(f"The sum of {value1} and {value2} is {int(value1) + int(value2)}")
  except ValueError:
    print("Please enter valid numbers.")

def subtraction():
  try:
    value1 = input("Enter a number:")
    value2 = input("Enter another number:")
    print(f"The difference of {value1} and {value2} is {int(value1) - int(value2)}")
  except ValueError:
    print("Please enter valid numbers.")

def multiplication():
  try:
    value1 = input("Enter a number:")
    value2 = input("Enter another number:")
    print(f"The product of {value1} and {value2} is {int(value1) * int(value2)}")
  except ValueError:
    print("Please enter valid numbers.")

def division():
  try:
    value1 = input("Enter a number:")
    value2 = input("Enter another number:")
    if int(value2) == 0:
      print("Cannot divide by zero.")
    else:
      print(f"The quotient of {value1} and {value2} is {int(value1) / int(value2)}")
  except ValueError:
    print("Please enter valid numbers.")