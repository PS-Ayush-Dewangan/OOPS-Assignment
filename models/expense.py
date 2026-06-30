from abc import ABC, abstractmethod
from datetime import date


class Expense(ABC):
    """Abstract base class representing a generic expense."""

    def __init__(self, title: str, amount: float, expense_date: date = None):
        self.__title = title                          # Encapsulated
        self.__amount = amount                        # Encapsulated
        self.__date = expense_date or date.today()    # Encapsulated

    # --- Getters ---
    def get_title(self):
        return self.__title

    def get_amount(self):
        return self.__amount

    def get_date(self):
        return self.__date

    # --- Setters with validation ---
    def set_amount(self, amount: float):
        if amount < 0:
            raise ValueError("Amount cannot be negative.")
        self.__amount = amount

    def set_title(self, title: str):
        if not title.strip():
            raise ValueError("Title cannot be empty.")
        self.__title = title

    @abstractmethod
    def get_category(self) -> str:
        """Each subclass must define its own category."""
        pass

    @abstractmethod
    def summary(self) -> str:
        """Each subclass must provide its own summary format."""
        pass

    def __str__(self):
        return self.summary()
