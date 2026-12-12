import calculator
import common
common.options()

chosen_method = calculator.choose_method()
print(f"You chose: {chosen_method}")
calculator.calculate(chosen_method)