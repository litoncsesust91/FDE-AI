# FDE-AI

A beginner Python calculator project. It currently displays addition, subtraction, multiplication, and division choices, then asks the user to enter an operation symbol.

## What I have learned so far

- Use `input()` to get text typed by the user; it does not require importing a module.
- Define functions to organize reusable behavior, such as the calculator operations in `calculator.py`.
- Import a Python file from the same folder with `import calculator` and call its functions from `main.py`.
- Use `if`/`elif` to choose which operation to run based on the user's selection.
- Convert input text to integers with `int()` before doing arithmetic.
- Use f-strings to display values in output messages.
- Use `try`/`except ValueError` to handle input that cannot be converted to a number.
- Check for division by zero before dividing.
- Split a program across modules to keep the main flow and operation functions organized.

## Run the program

From this folder, run:

```powershell
python main.py
```

The current menu asks for an operation symbol (+, -, \*, or /) and then performs the selected calculation.
