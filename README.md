# Python Exception Handling

A beginner-friendly collection of small Python programs demonstrating common runtime exceptions and how to handle them.

## What is exception handling?

An exception is an error detected while a program is running. Exception handling lets a program respond to an error instead of stopping unexpectedly.

Python's main exception-handling keywords:

- `try`: contains code that might raise an exception.
- `except`: catches and handles a matching exception.
- `else`: runs when the `try` block finishes without an exception.
- `finally`: runs whether an exception happened or not.
- `raise`: deliberately raises an exception.

## Topics covered

| File | Topic |
|---|---|
| `01_zero_division.py` | `ZeroDivisionError` |
| `02_type_error.py` | `TypeError` |
| `03_name_error.py` | `NameError` |
| `04_index_error.py` | `IndexError` |
| `05_value_error.py` | `ValueError` |
| `06_key_error.py` | `KeyError` |
| `07_overflow_error.py` | `OverflowError` |
| `08_underflow_condition.py` | Floating-point underflow condition |
| `09_recursion_error.py` | `RecursionError` |
| `10_input_error.py` | Handling invalid user input |

## How to run

1. Install Python 3 if it is not already installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run an example, for instance:

   ```bash
   python examples/01_zero_division.py
   ```

Run any other example by replacing the filename.

On some Linux systems, use `python3` instead of `python`.

## Important notes

- `InputError` is not a built-in Python exception. Invalid text converted to a number commonly raises `ValueError`; this project demonstrates that input-validation case.
- Python does not provide a built-in `UnderflowError`. Floating-point underflow usually produces a subnormal number or `0.0` rather than raising an exception.
- The examples intentionally trigger errors inside `try` blocks so you can see how `except` handles them.

## Learning objective

Understand common Python runtime exceptions and practise writing programs with `try`, `except`, `else`, `finally`, and `raise`.
