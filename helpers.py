# helpers.py
import json
import os

DATA_FILE = "transactions.json"   # file used to persist data
CATEGORIES = ["Food", "Travel", "Bills", "Entertainment", "Salary", "Other"]

def load_transactions():
    """Load transactions from file, return list (safe)."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    # Keep only valid dict entries
                    cleaned = []
                    for item in data:
                        if (isinstance(item, dict) and
                            'description' in item and
                            'category' in item and
                            'type' in item and
                            'amount' in item):
                            cleaned.append(item)
                    return cleaned
        except Exception:
            pass
    return []

def save_transactions(transactions):
    """Save transactions list to file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(transactions, f, indent=4)
    except Exception as e:
        print("Failed to save:", e)

def add_transaction(transactions):
    """
    Add a transaction with validation. Saves automatically.
    Returns the created transaction dict or None on failure.
    """
    # Description
    while True:
        desc = input("Enter description: ").strip()
        if not desc:
            print("Description cannot be empty. Try again.")
            continue
        if any(ch.isdigit() for ch in desc):
            print("Description should not contain numbers. Try again.")
            continue
        break

    # Category (choose from list)
    print("Categories:", ", ".join(CATEGORIES))
    while True:
        cat = input("Enter category: ").strip().title()
        if cat not in CATEGORIES:
            print("Invalid category. Choose from the list above.")
            continue
        break

    # Type
    while True:
        t_type = input("Enter type (Income/Expense): ").strip().title()
        if t_type not in ("Income", "Expense"):
            print("Type must be 'Income' or 'Expense'. Try again.")
            continue
        break

    # Amount
    while True:
        amt_str = input("Enter amount: ").strip()
        try:
            amt = float(amt_str)
            if amt <= 0:
                print("Amount must be greater than 0.")
                continue
            amt = round(amt, 2)
            break
        except ValueError:
            print("Amount must be a number. Try again.")

    entry = {
        "description": desc.title(),
        "category": cat,
        "type": t_type,
        "amount": amt
    }
    transactions.append(entry)
    save_transactions(transactions)
    print("✅ Transaction added and saved.")
    return entry

def display_transactions(transactions):
    """Print all transactions in a readable format."""
    if not transactions:
        print("No transactions yet.")
        return
    print("\n--- All Transactions ---")
    for i, t in enumerate(transactions, start=1):
        print(f"{i}. {t.get('description','')} | {t.get('category','')} | {t.get('type','')} | {t.get('amount','')}")
    print(f"Total entries: {len(transactions)}")

def calculate_summary(transactions):
    """Calculate & print totals and category-wise expense summary."""
    total_income = sum(t.get('amount', 0) for t in transactions if t.get('type','').lower() == 'income')
    total_expense = sum(t.get('amount', 0) for t in transactions if t.get('type','').lower() == 'expense')
    balance = total_income - total_expense

    # category-wise expenses
    cat_spend = {}
    for cat in CATEGORIES:
        cat_spend[cat] = round(sum(t['amount'] for t in transactions if t.get('category') == cat and t.get('type','').lower()=='expense'), 2)

    # Print
    print("\n--- Summary ---")
    print(f"Total Income : {round(total_income,2)}")
    print(f"Total Expense: {round(total_expense,2)}")
    print(f"Balance      : {round(balance,2)}")
    print("\nCategory-wise Expenses:")
    for k, v in cat_spend.items():
        print(f"  {k}: {v}")

    return {
        "total_income": round(total_income,2),
        "total_expense": round(total_expense,2),
        "balance": round(balance,2),
        "by_category": cat_spend
    }

def recursive_sum_expenses(transactions, n=None):
    """
    Recursive sum of expense amounts.
    If n is None, compute for all transactions.
    """
    if n is None:
        n = len(transactions)
    if n <= 0:
        return 0.0
    last = transactions[n-1]
    add = last.get('amount', 0) if last.get('type','').lower() == 'expense' else 0.0
    return recursive_sum_expenses(transactions, n-1) + add

