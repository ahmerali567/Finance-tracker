# gui.py - Stylish Tkinter GUI for Personal Finance Tracker
import tkinter as tk
from tkinter import ttk, messagebox
import json

transactions = []

# ====== Data Handling ======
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

# ====== Core Functions ======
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
    except ValueError as e:
        messagebox.showerror("Error", str(e))

def delete_transaction_gui():
    selected = listbox.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a transaction to delete.")
        return
    index = listbox.index(selected[0])
    confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this transaction?")
    if confirm:
        transactions.pop(index)
        save_data()
        update_list()

def update_list():
    listbox.delete(*listbox.get_children())
    for t in transactions:
        listbox.insert("", "end", values=(t['description'], t['category'], t['type'], t['amount']))
    update_summary()

def update_summary():
    income = sum(t['amount'] for t in transactions if t['type'] == "Income")
    expense = sum(t['amount'] for t in transactions if t['type'] == "Expense")
    balance = income - expense
    summary_label.config(
        text=f"Income: {income:.2f}   |   Expense: {expense:.2f}   |   Balance: {balance:.2f}"
    )

def clear_fields():
    desc_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

# ====== UI ======
root = tk.Tk()
root.title("💰 Personal Finance Tracker")
root.geometry("700x500")
root.configure(bg="#f4f6f8")
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"), background="#374151", foreground="white")
style.configure("Treeview", font=("Segoe UI", 10), rowheight=28)

header = tk.Label(root, text="Personal Finance Tracker", bg="#374151", fg="white",
                  font=("Segoe UI", 18, "bold"), pady=10)
header.grid(row=0, column=0, columnspan=2, sticky="ew")

# Input Fields
form_frame = tk.Frame(root, bg="#f4f6f8")
form_frame.grid(row=1, column=0, columnspan=2, pady=10)

tk.Label(form_frame, text="Description", bg="#f4f6f8").grid(row=0, column=0, padx=5, pady=5, sticky="e")
desc_entry = tk.Entry(form_frame, width=25)
desc_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(form_frame, text="Category", bg="#f4f6f8").grid(row=1, column=0, padx=5, pady=5, sticky="e")
category_var = tk.StringVar(value="Food")
ttk.Combobox(form_frame, textvariable=category_var, values=["Food", "Travel", "Other"],
             state="readonly", width=22).grid(row=1, column=1, padx=5, pady=5)

tk.Label(form_frame, text="Amount", bg="#f4f6f8").grid(row=0, column=2, padx=5, pady=5, sticky="e")
amount_entry = tk.Entry(form_frame, width=20)
amount_entry.grid(row=0, column=3, padx=5, pady=5)

tk.Label(form_frame, text="Type", bg="#f4f6f8").grid(row=1, column=2, padx=5, pady=5, sticky="e")
type_var = tk.StringVar(value="Expense")
ttk.Combobox(form_frame, textvariable=type_var, values=["Income", "Expense"],
             state="readonly", width=17).grid(row=1, column=3, padx=5, pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#f4f6f8")
btn_frame.grid(row=2, column=0, columnspan=2, pady=5)
tk.Button(btn_frame, text="➕ Add Transaction", command=add_transaction_gui, bg="#22c55e",
          fg="white", font=("Segoe UI", 10, "bold"), padx=10, pady=5).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="🗑 Delete Selected", command=delete_transaction_gui, bg="#ef4444",
          fg="white", font=("Segoe UI", 10, "bold"), padx=10, pady=5).grid(row=0, column=1, padx=10)

# Table
cols = ("Description", "Category", "Type", "Amount")
listbox = ttk.Treeview(root, columns=cols, show="headings", height=10)
for c in cols:
    listbox.heading(c, text=c)
listbox.grid(row=3, column=0, columnspan=2, padx=15, pady=10, sticky="nsew")

# Summary
summary_label = tk.Label(root, text="Income: 0 | Expense: 0 | Balance: 0",
                         font=("Segoe UI", 12, "bold"), bg="#f4f6f8", fg="#374151")
summary_label.grid(row=4, column=0, columnspan=2, pady=10)

# Init
load_data()
update_list()
root.mainloop()
