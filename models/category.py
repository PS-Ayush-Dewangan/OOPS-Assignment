from datetime import date
from models.expense import Expense


class FoodExpense(Expense):
    """Represents a food-related expense."""

    def __init__(self, title: str, amount: float, expense_date: date = None):
        super().__init__(title, amount, expense_date)

    def get_category(self) -> str:
        return "Food"

    def summary(self) -> str:
        return f"[{self.get_category()}] {self.get_title()} — ${self.get_amount():.2f} on {self.get_date()}"


class TransportExpense(Expense):
    """Represents a transport-related expense."""

    def __init__(self, title: str, amount: float, expense_date: date = None):
        super().__init__(title, amount, expense_date)

    def get_category(self) -> str:
        return "Transport"

    def summary(self) -> str:
        return f"[{self.get_category()}] {self.get_title()} — ${self.get_amount():.2f} on {self.get_date()}"


class EntertainmentExpense(Expense):
    """Represents an entertainment-related expense."""

    def __init__(self, title: str, amount: float, expense_date: date = None):
        super().__init__(title, amount, expense_date)

    def get_category(self) -> str:
        return "Entertainment"

    def summary(self) -> str:
        return f"[{self.get_category()}] {self.get_title()} — ${self.get_amount():.2f} on {self.get_date()}"
