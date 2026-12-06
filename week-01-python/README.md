# Week 1: Python Basics

**Dates:** December 1 to 7, 2026
**Status:** Done
**Learning from:** the [Jam with AI roadmap video](https://www.youtube.com/watch?v=MTt0CeDNvKE) and the [Datalumina Python basics course](https://python.datalumina.com/basics)

This was my first week writing Python. I set up my tools, then worked through the basics one topic at a time, writing a small script for each one.

## What I set up
- Python 3.12 managed with [uv](https://docs.astral.sh/uv/)
- VS Code on my Mac
- Git and the GitHub CLI, and this repo

## What I practiced

| # | File | Topic |
|---|------|-------|
| 1 | [01_hello.py](01_hello.py) | My first program with `print()` |
| 2 | [02_variables.py](02_variables.py) | Variables and naming rules (snake_case) |
| 3 | [03_data_types.py](03_data_types.py) | Numbers, strings, booleans, type conversion |
| 4 | [04_operators.py](04_operators.py) | Math, comparison and logic operators, `+=` |
| 5 | [05_string_manipulation.py](05_string_manipulation.py) | f-strings and string methods like `strip`, `replace`, `find` |
| 6 | [06_if_statements.py](06_if_statements.py) | `if` / `elif` / `else`, plus a small program that reads input |
| 7 | [07_loops.py](07_loops.py) | `for` loops with `range()`, `while` loops |
| 8 | [08_lists.py](08_lists.py) | Indexing, slicing, adding and removing items |
| 9 | [09_dictionaries.py](09_dictionaries.py) | Key-value pairs, `.get()`, nested dictionaries |
| 10 | [10_tuples.py](10_tuples.py) | Immutable sequences and unpacking |
| 11 | [11_sets.py](11_sets.py) | Unique values and fast membership checks |
| 12 | [13_functions.py](12_functions.py) | Defining functions, parameters, `return` |

## Mini projects
Three small programs in [projects/](projects/) that use everything from this week together.

| Project | What it does |
|---------|--------------|
| [expense.py](projects/expense.py) | Expense tracker with a menu: add expenses, see total spent, spending by category, and the biggest expense. Rejects negative or non-number amounts. |
| [word_stats.py](projects/word_stats.py) | Analyzes a paragraph: counts words and sentences, finds the 5 most common words (skipping filler words) and the longest word. |
| [quiz.py](projects/quiz.py) | Multiple-choice quiz that shuffles 5 questions, keeps score, gives a grade, and lets you play again. |

## Key takeaways
- **Indentation is part of Python's syntax.** Python uses 4 spaces where other languages use `{}`. Wrong indentation means the code won't run.
- **Errors are clues, not failures.** An error message tells me the file, the line, and what went wrong.
- **`/` always gives a float, `//` rounds down.** `10 / 2` is `5.0`, and `10 // 3` is `3`.
- **`input()` always returns a string.** I had to convert it with `int()` before comparing it to a number.
- **f-strings are the cleanest way to build text.** `f"{name} is {age}"` beats `name + " is " + str(age)`.
- **Pick the right container:**
  - List: ordered and changeable
  - Dictionary: look things up by a key
  - Tuple: fixed data that shouldn't change
  - Set: only unique items, and fast `in` checks
- **Functions let me write logic once and reuse it.** `return` hands a value back; `print()` only shows it.
- **`try` / `except ValueError` catches bad input** instead of letting the program crash.
- **`dict.get()` is safer than `dict["key"]`.** It returns `None` or a default instead of crashing when the key is missing.

## What broke
- In `expense.py`, I checked for an empty list with `len(item_list) < 0`, which is never true. Showing the summary with no expenses crashed. The fix is `if not item_list:`.
- In `04_operators.py`, I wrote `score = score + 10` before `score` existed. Running the file would stop with a `NameError`, so I added `score = 0` first. A variable has to be given a value before you can use it.

## How to run
From the repo root:

```bash
uv run python week-01-python/01_hello.py
uv run python week-01-python/projects/quiz.py
```

`06_if_statements.py` and the mini projects ask you to type answers in the terminal.

## Next week
Week 2: classes, modules, working with files, and error handling.
