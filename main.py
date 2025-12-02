'''main code'''

import pandas as pd
import matplotlib.pyplot as plt 
from datetime import datetime
import os


'''normalising the categories (in order to clean data)'''

CATEGORY_MAP = {
    "grocery": "Groceries",
    "groceries": "Groceries",
    "Grocery": "Groceries",

    "restaurant": "Food",
    "snack": "Food",
    "snacks": "Food",
    "food": "Food",


    "transport": "Transport",
    "bus": "Transport",
    "taxi": "Transport",
    "fuel": "Transport",

    "rent": "Rent",

    "bills": "Bills",
    "utilities": "Bills",
    "Utilities": "Bills",
    "Electricity": "Bills",
    "electricity": "Bills",
    "Water": "Bills",
    "water": "Bills",
    "Internet": "Bills",
    "internet": "Bills",

    "shopping": "Shopping",
    "clothes": "Shopping",
    "Clothes": "Shopping",

    "entertainment": "Entertainment",
    "subscription": "Entertainment",

    "misc": "Miscellaneous",
    "miscellaneous": "Miscellaneous",

}

def normaliseCategory(rawCategory):
    ''' clean and map user category input to normalised category names'''
    cleaned = rawCategory.strip().lower()
    return CATEGORY_MAP.get(cleaned, cleaned.title())

def ensure_csv_exists(path="expenses.csv"):
    """Make sure the CSV exists and has headers."""
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write("date,category,amount\n")
    
def loadExpenses(path="expenses.csv"):
    """Load CSV into a DataFrame with safe parsing for amount."""
    ensure_csv_exists(path)
    df = pd.read_csv(path)
    # If file is empty (only headers), return empty DataFrame with correct dtypes
    if df.empty:
        df = pd.DataFrame(columns=["date", "category", "amount"])
    # Ensure amount is numeric; invalid entries become NaN and then 0.0
    if "amount" in df.columns:
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0.0)
    return df

def saveExpenses(df, path="expenses.csv"):
    """Save DataFrame to CSV."""
    df.to_csv(path, index=False)

def showSummary(df):
    """Print spending totals by category and overall total."""
    if df.empty:
        print("\nNo expenses recorded yet.")
        return
    summary = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    print("\n--- Expense Summary by Category ---")
    print(summary.to_string())
    print(f"\nTotal spent: {df['amount'].sum():.2f}")

def showChart(df):
    """Plot spending by category as a bar chart and a pie chart."""
    if df.empty:
        print("\nNo expenses to show.")
        return
    summary = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    # Bar chart
    summary.plot(kind="bar", legend=False)
    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.show()
    # Pie chart
    if len(summary) > 1:
        summary.plot(kind="pie", autopct="%1.1f%%")
        plt.ylabel("")  # remove default ylabel
        plt.title("Spending Distribution")
        plt.tight_layout()
        plt.show()

def addExpense(df):
    """Interactive flow to add a new expense (with normalization and validation)."""
    date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date_input == "":
        date_str = datetime.now().strftime("%Y-%m-%d")
    else:
        # simple validation of format (does not check calendar correctness beyond parsing)
        try:
            parsed = datetime.strptime(date_input, "%Y-%m-%d")
            date_str = parsed.strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD. Expense not added.")
            return df
    print("\nChoose a category or type your own:")
    print("1. Food")
    print("2. Transport")
    print("3. Bills")
    print("4. Shopping")
    print("5. Entertainment")
    print("6. Miscellaneous")
    print("7. Type a custom category")
    catChoice = input("Enter option (1-7): ").strip()
    
    if catChoice == "1":
        categoryRaw = "Food"
    elif  catChoice == "2":
        categoryRaw = "Transport"
    elif catChoice == "3":
        categoryRaw = "Bills"
    elif catChoice == "4":
        categoryRaw = "Shopping"
    elif catChoice == "5":
        categoryRaw = "Entertainment"
    elif catChoice == "6":
        categoryRaw = "Miscellaneous"
    elif catChoice == "7":
        categoryRaw = input("Enter custom category: ").strip()
        if categoryRaw == "":
            print("Empty category. Expense not added.")
            return df
    else:
        print("Invalid choice. Expense not added.")
        return df
    
    category = normaliseCategory(categoryRaw)

    try:
        amountInput = input("Enter amount (numbers only, e.g. 45.99): ").strip()
        # allow commas (e.g., 1,200.50) by removing commas before conversion
        amount = float(amountInput.replace(",", ""))
        if amount < 0:
            print("Amount cannot be negative. Expense not added.")
            return df
    except ValueError:
        print("Invalid amount. Expense not added.")
        return df
    
    # Build new row and append
    new_row = pd.DataFrame({
        "date": [date_str],
        "category": [category],
        "amount": [amount]
    })

    df = pd.concat([df, new_row], ignore_index=True)
    saveExpenses(df)
    print("\nExpense added successfully!")
    return df

'''Main Menu'''

def main():
    df = loadExpenses()
    while True:
        print("\n--- Expense Tracker Menu ---")
        print("1. View Summary")
        print("2. View Chart")
        print("3. Add a New Expense")
        print("4. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            showSummary(df)
        elif choice == "2":
            showChart(df)
        elif choice == "3":
            df = addExpense(df)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

    


    
    

    
