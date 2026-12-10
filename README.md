Name: Nayef Saeed Alnaemi
P Number: P507348

## Declaration of own work

I confirm that this assessment is my own work.
Where I have referred to online sources, I have provided comments detailing the reference and
included a link to the source.

## Description

Personal Expense and Budget Tracker is Python program for
recording day-to-day spending and seeing where money goes. Each transaction
stores a date, an amount, a category (Food, Transport, Bills, Fun or Other)
and an optional note.

From a numbered menu, the user can:

1. Add a transaction
2. View all transactions in a table
3. Edit or delete a transaction by its ID
4. Sort transactions by date, amount or category, ascending or descending
5. Monthly summary of spending per category
6. Bar chart of total spending per category
7. Save and exit as Data is saved to and loaded automatically the next 
time the program starts.

Inputs are validated. Amounts must be positive numbers, dates must be
real dates in YYYY-MM-DD format and not in the future. Categories and
menu choices must be from the allowed list. Invalid input shows an error.

## Libraries used

- matplotlib
- json
- os
- datetime

## Installation

1. Install Python 3.8
2. Unzip folder
3. Install requirements using 
   pip install -r requirements.txt
   
## How to run

From inside the expense-tracker folder:
python main.py

Type no. of menu option and press Enter. First time run says "No saved 
data found" and starts with an empty list. data folder and 
transactions.json are created when 0. Save and exit. When chart opens 
in a new window, close window to return to the menu

## Development, testing and improvement

The program was planned in a draft and then built in small steps. 
Each step was committed to GitHub. This included project setup, 
menu loop, input validation, adding, viewing and editing transactions.
Also sorting, monthly summary and chart. Each new feature was connected 
to menu through MENU_ACTIONS dictionary.

Original plan was to include searching, budgets, CSV import/export and 
backup files. Scope was reviewed and these were removed. Instead of
initially planning with hand written search functions, searching is
done with a linear search now. Two bugs found during testing were fixed.
Menu printed function names instead. Also option with no matching function 
caused a KeyError. All the inputs were tested manually, before committing.

Repository: https://github.com/nyf1304-wq/expense-tracker