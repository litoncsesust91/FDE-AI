# FDE-AI

This project is a small Python addition program. It asks for two numbers and displays their sum.

## What I have learned so far

- `input()` gets text typed by the user; it does not require importing a module.
- Define reusable behavior in a function. The addition program is in the `addition()` function in `addition.py`.
- Import a Python file from the same folder with `import addition`, then call its function with `addition.addition()`.
- Convert input text to integers with `int()` before adding numbers.
- Use an f-string to include values in a message.
- Use `try` and `except ValueError` to handle input that cannot be converted to an integer.
- Keep related code in separate files and call it from `main.py`.

## Run the program

From this folder, run:

```powershell
python main.py
```

Enter two whole numbers when prompted. The program prints their sum, or asks for valid numbers if the input is not a whole number.
