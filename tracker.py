from models.expense import Expense


class ExpenseTracker:
    """Manages a collection of expenses."""

    def __init__(self, owner: str):
        self.__owner = owner
        self.__expenses: list[Expense] = []

    def add_expense(self, expense: Expense):
        self.__expenses.append(expense)
        print(f"  Added: {expense.summary()}")

    def get_total(self) -> float:
        total = 0
        for expense in self.__expenses:
            total += expense.get_amount()
        return total

    def get_by_category(self, category: str) -> list:
        return [e for e in self.__expenses if e.get_category().lower() == category.lower()]

    def show_all(self):
        if not self.__expenses:
            print("No expenses recorded.")
            return
        print(f"\n{'='*45}")
        print(f"  Expense Report for: {self.__owner}")
        print(f"{'='*45}")
        for expense in self.__expenses:
            print(f"  {expense}")          # Polymorphism: each expense prints its own summary
        print(f"{'='*45}")
        print(f"  TOTAL: ${self.get_total():.2f}")
        print(f"{'='*45}\n")

    def show_category_summary(self):
        categories = {}
        for expense in self.__expenses:
            cat = expense.get_category()
            categories[cat] = categories.get(cat, 0) + expense.get_amount()

        print(f"\n  --- Category Breakdown ---")
        for cat, total in categories.items():
            print(f"  {cat}: ${total:.2f}")
