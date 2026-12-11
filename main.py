import calculator

chosen_method = calculator.choose_method()
print(f"You chose: {chosen_method}")
if chosen_method == '+':
    calculator.addition()
elif chosen_method == '-':
    calculator.subtraction()
elif chosen_method == '*':
    calculator.multiplication()
elif chosen_method == '/':
    calculator.division()