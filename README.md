# Expense tracker

A small command-line program, written in Python, to record your expenses and see the total by category.

## Features

- Add an expense (amount and category), with input validation
- Summary of the expenses by category, with the overall total
- Automatic saving to a JSON file

## Installation and usage

You need Python 3.10 or newer.

```
git clone https://github.com/LoicCodex/budget-tracker
cd budget-tracker
python main.py
```

To launch the web interface:

```
pip install -r requirements.txt
python -m streamlit run app.py
```

## What this project taught me

- The basics of Python: functions, loops, dictionaries
- Handling errors with `try` / `except`
- Reading and writing JSON files
- Git and GitHub: commits, branches, merging

## Ideas for improvement

- Add a date to each expense
- Delete or edit an expense
- Plot the expenses with matplotlib
