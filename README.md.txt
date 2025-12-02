# Expense Tracker (Python, CSV and Pandas)
A simple command-line Expense Tracking Application built using Python, Pandas and Matplotlib.
This program allows the user to:

- Add expense with category and amount.
- Automatically clean and normalise category names.
- View total spending by category.
- Visualise spending using the bar and pie charts.
- Store all data in CSV file ('expenses.csv')

## Features 

### Add New Expenses
- Choose from predefined categories OR type a custom one.
- Automatic category normalisation (e.g. “bus”, “taxi”, “transport” → **Transport**).
- Validates date format and amount format.
- Automatically saves everything to `expenses.csv`.

### View Summary 
Shows:
- Total spent per category.
- Overall total spending.
- Sorted by highest spending.

### Visual Charts
The app generates:
- Bar chart (spending by category).
- Pie chart (percentage breakdown.

### Data stored in CSV
Your data is saved in 'expenses.csv'
You can open this in Excel, Google Sheets or any text editor.

## Technologies used
- Python 3
- Pandas (data handling)
- Matplotlib (charts)
- CSV file for storage

## Installation

### Install Dependencies 
Open your terminal/command prompt and run:
pip install pandas matplotlib

### Make sure your project files look like:

expense-tracker/
│
├── main.py
├── expenses.csv
├── README.md
└── requirements.txt

## Running the Program
In the terminal:
python main.py
You will see:
--- Expense Tracker Menu ---

1. View Summary

2. View Chart

3. Add a New Expense

4. Exit

## Example CSV Format

date,category,amount
2025-01-01,Food,45.99
2025-01-02,Transport,10.00
2025-01-03,Bills,150.00

## How to Test the App

1. Run the program  
2. Add an expense  
3. Check that the CSV updates  
4. Run “View Summary”  
5. Run “View Chart”  
6. Add custom categories and watch normalisation happen  
7. Open the CSV in Excel to confirm updates 

## Future Improvements
- Delete/edit expenses
- GUI version
- Cloud database
- Monthly summary filtering

## Author 
Created By Andrea Sarwan.
GitHub: hhtps://github.com/Andrea-str


