# 💸 Personal Expense Tracker

A simple yet complete **Personal Expense Tracker** built in **Python**, demonstrating all core **Object-Oriented Programming (OOP)** concepts including Abstraction, Encapsulation, Inheritance, and Polymorphism.

---

## 📁 Project Structure

```
OOPS project/
├── models/
│   ├── __init__.py          # Makes models a Python package
│   ├── expense.py           # Abstract base class — Abstraction + Encapsulation
│   └── category.py          # Child classes — Inheritance + Polymorphism
├── tracker.py               # ExpenseTracker class — core logic
├── main.py                  # Entry point — runs the program
└── README.md
```

---

## ▶️ How to Run

Make sure Python is installed, then run:

```bash
py main.py
```

---

## 📌 OOP Concepts Used

| Concept | Where Applied |
|---|---|
| **Classes & Objects** | `Expense`, `FoodExpense`, `TransportExpense`, `EntertainmentExpense`, `ExpenseTracker` |
| **Encapsulation** | Private attributes `__title`, `__amount`, `__date` with getters/setters in `expense.py` |
| **Abstraction** | `Expense` is an abstract class using `ABC`; `get_category()` and `summary()` are abstract methods |
| **Inheritance** | `FoodExpense`, `TransportExpense`, `EntertainmentExpense` all inherit from `Expense` |
| **Polymorphism** | `show_all()` in `tracker.py` calls `expense.summary()` — each type responds differently |
| **Functions** | Used throughout all classes for logic, validation, and display |

---

## 🔍 File-by-File Breakdown

### `models/expense.py` — Abstract Base Class

- Defines the `Expense` class that inherits from Python's built-in `ABC` (Abstract Base Class)
- Stores three **private** (encapsulated) attributes: `__title`, `__amount`, `__date`
- Provides **getters** (`get_title`, `get_amount`, `get_date`) to safely read the data
- Provides **setters** (`set_title`, `set_amount`) with input validation — rejects negative amounts and empty titles
- Declares two **abstract methods** that every subclass must implement:
  - `get_category()` — returns the expense type
  - `summary()` — returns a formatted string description

```python
# You cannot do this — Expense is abstract:
e = Expense("Lunch", 10)  # ❌ TypeError

# You must use a subclass:
e = FoodExpense("Lunch", 10)  # ✅ Works
```

---

### `models/category.py` — Concrete Subclasses

- Contains three classes: `FoodExpense`, `TransportExpense`, `EntertainmentExpense`
- Each inherits from `Expense` using `super().__init__(...)` to reuse the parent constructor
- Each overrides `get_category()` and `summary()` with its own implementation

```python
class FoodExpense(Expense):
    def get_category(self): return "Food"
    def summary(self): return f"[Food] {self.get_title()} — ${self.get_amount():.2f} on {self.get_date()}"
```

---

### `tracker.py` — ExpenseTracker Class

- Manages a private list `__expenses` of all added `Expense` objects
- Key methods:
  - `add_expense(expense)` — appends an expense and confirms it
  - `get_total()` — loops through all expenses and sums amounts
  - `get_by_category(category)` — returns filtered list by category name
  - `show_all()` — prints full expense report with total
  - `show_category_summary()` — prints totals grouped by category

Polymorphism is used inside `show_all()`:
```python
for expense in self.__expenses:
    print(f"  {expense}")  # calls summary() — different output per expense type
```

---

### `main.py` — Entry Point

- Creates an `ExpenseTracker` for `"Ali Hassan"`
- Adds 6 expenses across 3 categories
- Displays the full report, category breakdown, and filtered food expenses
- Demonstrates setter validation by catching a `ValueError` on a negative amount

---

## 🖥️ Sample Output

```
  Personal Expense Tracker
  ========================

Adding expenses...

  Added: [Food] Lunch at Cafe — $12.50 on 2025-06-01
  Added: [Food] Grocery Shopping — $45.00 on 2025-06-02
  Added: [Transport] Uber Ride — $8.75 on 2025-06-02
  Added: [Transport] Monthly Bus Pass — $30.00 on 2025-06-01
  Added: [Entertainment] Netflix Subscription — $15.99 on 2025-06-01
  Added: [Entertainment] Cinema Ticket — $11.00 on 2025-06-03

=============================================
  Expense Report for: Ali Hassan
=============================================
  [Food] Lunch at Cafe — $12.50 on 2025-06-01
  [Food] Grocery Shopping — $45.00 on 2025-06-02
  [Transport] Uber Ride — $8.75 on 2025-06-02
  [Transport] Monthly Bus Pass — $30.00 on 2025-06-01
  [Entertainment] Netflix Subscription — $15.99 on 2025-06-01
  [Entertainment] Cinema Ticket — $11.00 on 2025-06-03
=============================================
  TOTAL: $123.24
=============================================

  --- Category Breakdown ---
  Food: $57.50
  Transport: $38.75
  Entertainment: $26.99

  --- Food Expenses Only ---
  [Food] Lunch at Cafe — $12.50 on 2025-06-01
  [Food] Grocery Shopping — $45.00 on 2025-06-02

  --- Updating an expense amount ---
  Updated amount: $25.50

  --- Testing invalid amount (negative) ---
  Error caught: Amount cannot be negative.
```

---

## 🐛 Debugging Report

### Bug Description

An intentional bug was introduced in the `get_total()` method inside `tracker.py`. The return statement was modified to subtract 100 from the computed total.

**Buggy Code:**
```python
def get_total(self) -> float:
    total = 0
    for expense in self.__expenses:
        total += expense.get_amount()
    return total - 100   # ← BUG: incorrectly subtracts 100
```

---

### Expected Result

The method should return the **exact sum of all expense amounts**.

| Category | Expenses | Subtotal |
|---|---|---|
| Food | $12.50 + $45.00 | $57.50 |
| Transport | $8.75 + $30.00 | $38.75 |
| Entertainment | $15.99 + $11.00 | $26.99 |

**Expected Total: `$123.24`**

---

### Actual Result (with bug)

```
TOTAL: $23.24
```

The displayed total was **$100.00 less** than the correct value — a silent, misleading arithmetic error.

---

### Root Cause

The `return` statement had an extra `- 100` that was not part of the logic. Since Python does not raise any error for arithmetic operations, this bug went undetected at runtime and silently produced a wrong result every single time.

---

### Debugging Steps

1. Ran `main.py` — the TOTAL showed `$23.24`, which looked too low.
2. Manually calculated all 6 expenses and confirmed the correct total is `$123.24`.
3. Opened `tracker.py` and carefully read through the `get_total()` method.
4. Spotted `return total - 100` — clearly wrong.
5. Added a temporary debug print before the return to verify the loop was correct:
   ```python
   print(total)   # printed 123.24 — loop was fine, only return was wrong
   return total - 100
   ```
6. Confirmed the bug was isolated to the return statement.

---

### Final Fix

```python
# Before (buggy)
return total - 100

# After (fixed)
return total
```

Removing `- 100` restored the correct total of **`$123.24`**.

---


