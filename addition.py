def addition():
  try:
    value1 = input("Enter a number:")
    value2 = input("Enter another number:")
    print(f"The sum of {value1} and {value2} is {int(value1) + int(value2)}")
  except ValueError:
    print("Please enter valid numbers.")