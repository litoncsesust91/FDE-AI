# FDE-AI

A beginner Python calculator project. It displays addition, subtraction, multiplication, and division choices, asks for an operator symbol, and asks for two whole numbers.

## What I have learned so far

- Use `input()` to get text typed by the user.
- Define functions to organize reusable behavior and pass a value, such as the chosen operator, into a function.
- Import a Python file from the same folder with `import calculator` and call its functions from `main.py`.
- Convert input text to integers with `int()` before doing arithmetic.
- Use f-strings to include values in output messages.
- Use `try`/`except ValueError` to handle input that cannot be converted to an integer.
- Check for division by zero before dividing.
- Separate the main program flow from calculator functions by using modules.

## How the calculator changed

The earlier version had a separate function for each operation, and `main.py` used `if`/`elif` to call the matching function. The current version uses one shared `chosen_method(choice)` function for all four operations. `main.py` passes the selected symbol through `calculate(choice)`. This reduces repeated prompts and error handling.

The current version uses `eval()` to calculate the non-division operations and does not validate the selected symbol before calculation. A useful next improvement is to replace `eval()` with explicit handling of the four supported symbols and show a clear message for an invalid choice.

## Why the current structure is an improvement

The shared function asks for the two numbers and handles invalid number input in one place. In the earlier version, each operation repeated those same steps. Passing the selected operator into one function also shows how a function parameter lets code respond to a value chosen elsewhere. This makes the current structure shorter and easier to maintain when shared behavior changes.

This is an improvement in organization, but it is not complete in safety or input handling yet: `eval()` should be removed, and unsupported operator choices should receive a clear message. The earlier separate-operation version avoided `eval()` by writing each arithmetic operation explicitly.

## Lessons from this example

- Repeated code can often be moved into a shared function.
- Function parameters let one function handle different choices.
- A module can hold related functions while `main.py` coordinates the program.
- A shorter implementation is not automatically safer or more reliable; validate user choices and use explicit supported operations.
- Handle expected errors, such as invalid numbers and division by zero, and consider what should happen for other unexpected input.
- Compare the organization, readability, and behavior of versions when deciding whether a change is an improvement.

## Run the program

From this folder, run:

```powershell
python main.py
```

Choose an operation using `+`, `-`, `*`, or `/`, then enter two whole numbers. Division by zero displays an error message.
