# gui.py - Stylish Tkinter GUI for Personal Finance Tracker
import tkinter as tk
from tkinter import ttk, messagebox
import json

transactions = []

# ========== Data Functions ==========
def load_data():
    global transactions
    try:
        with open("data.json", "r") as f:
            transactions = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        transactions = []

def save_data():
    with open("data.json", "w") as f:
        json.dump(transactions, f, indent=4)

# ========== Logic ==========
def add_transaction_gui():
    try:
        desc = desc_entry.get().strip().title()
        category = category_var.get()
        amount = float(amount_entry.get())
        t_type = type_var.get()

        if not desc or any(ch.isdigit() for ch in desc):
            raise ValueError("Description invalid")
        if amount <= 0:
            raise ValueError("Amount must be positive")

        t = {"description": desc, "category": category, "amount": amount, "type": t_type}
        transactions.append(t)
        save_data()
        update_list()
        clear_fields()
        messagebox.showinfo("Success", "Transaction Added Successfully!")
    except ValueError as e:
        messagebox.showerror("Error", str(e))

def update_list():
    # Clear existing
    for row in listbox.get_children():
        listbox.delete(row)
    # Insert all
    for i, t in enumerate(transactions):
        tag = "even" if i % 2 == 0 else "odd"
        listbox.insert("", "end", values=(t['description'], t['category'], t['type'], t['amount']), tags=(tag,))
    update_summary()

def update_summary():
    income = sum(t['amount'] for t in transactions if t['type'] == "Income")
    expense = sum(t['amount'] for t in transactions if t['type'] == "Expense")
    balance = income - expense
    summary_label.config(
        text=f"💰 Income: {income}     💸 Expense: {expense}     💵 Balance: {balance}"
    )

def clear_fields():
    desc_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

# ========== GUI Layout ==========
root = tk.Tk()
root.title("💼 Personal Finance Tracker")
root.geometry("720x500")
root.configure(bg="#f5f5f5")
root.resizable(True, True)

# --- Header ---
header = tk.Label(root, text="Personal Finance Tracker", font=("Segoe UI", 20, "bold"), bg="#374151", fg="white", pady=10)
header.pack(fill="x")

# --- Form Frame ---
form_frame = tk.Frame(root, bg="#f5f5f5", pady=10)
form_frame.pack(fill="x", padx=20)

tk.Label(form_frame, text="Description", bg="#f5f5f5").grid(row=0, column=0, padx=5, pady=5, sticky="e")
desc_entry = tk.Entry(form_frame, width=20)
desc_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(form_frame, text="Category", bg="#f5f5f5").grid(row=0, column=2, padx=5, pady=5, sticky="e")
category_var = tk.StringVar(value="Food")
ttk.Combobox(form_frame, textvariable=category_var, values=["Food", "Travel", "Bills", "Other"], width=18).grid(row=0, column=3, padx=5, pady=5)

tk.Label(form_frame, text="Amount", bg="#f5f5f5").grid(row=1, column=0, padx=5, pady=5, sticky="e")
amount_entry = tk.Entry(form_frame, width=20)
amount_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(form_frame, text="Type", bg="#f5f5f5").grid(row=1, column=2, padx=5, pady=5, sticky="e")
type_var = tk.StringVar(value="Expense")
ttk.Combobox(form_frame, textvariable=type_var, values=["Income", "Expense"], width=18).grid(row=1, column=3, padx=5, pady=5)

tk.Button(form_frame, text="➕ Add Transaction", command=add_transaction_gui, bg="#2563eb", fg="white",
          font=("Segoe UI", 10, "bold"), relief="flat", padx=10, pady=5).grid(row=2, column=0, columnspan=4, pady=10)

# --- Table Frame ---
table_frame = tk.Frame(root, bg="#f5f5f5")
table_frame.pack(fill="both", expand=True, padx=20)

cols = ("Description", "Category", "Type", "Amount")
listbox = ttk.Treeview(table_frame, columns=cols, show="headings", height=10)
for c in cols:
    listbox.heading(c, text=c)
    listbox.column(c, anchor="center", width=150)

# Add striped row styles
listbox.tag_configure("even", background="#e5e7eb")
listbox.tag_configure("odd", background="#ffffff")

listbox.pack(fill="both", expand=True)

# --- Summary Bar ---
summary_label = tk.Label(root, text="💰 Income: 0     💸 Expense: 0     💵 Balance: 0",
                         font=("Segoe UI", 12, "bold"), bg="#111827", fg="white", pady=8)
summary_label.pack(fill="x", side="bottom")

# ========== Start ==========
load_data()
update_list()
root.mainloop()
