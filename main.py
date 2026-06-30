from datetime import date
from models.category import FoodExpense, TransportExpense, EntertainmentExpense
from tracker import ExpenseTracker


def main():
    print("\n  Personal Expense Tracker")
    print("  ========================\n")

    tracker = ExpenseTracker("Ali Hassan")

    # --- Adding expenses ---
    print("Adding expenses...\n")
    tracker.add_expense(FoodExpense("Lunch at Cafe", 12.50, date(2025, 6, 1)))
    tracker.add_expense(FoodExpense("Grocery Shopping", 45.00, date(2025, 6, 2)))
    tracker.add_expense(TransportExpense("Uber Ride", 8.75, date(2025, 6, 2)))
    tracker.add_expense(TransportExpense("Monthly Bus Pass", 30.00, date(2025, 6, 1)))
    tracker.add_expense(EntertainmentExpense("Netflix Subscription", 15.99, date(2025, 6, 1)))
    tracker.add_expense(EntertainmentExpense("Cinema Ticket", 11.00, date(2025, 6, 3)))

    # --- Full report ---
    tracker.show_all()

    # --- Category summary ---
    tracker.show_category_summary()

    # --- Filter by category ---
    print("\n  --- Food Expenses Only ---")
    food_expenses = tracker.get_by_category("food")
    for e in food_expenses:
        print(f"  {e}")

    # --- Demonstrating encapsulation / setter validation ---
    print("\n  --- Updating an expense amount ---")
    lunch = FoodExpense("Dinner Update", 20.00)
    lunch.set_amount(25.50)
    print(f"  Updated amount: ${lunch.get_amount():.2f}")

    # --- Demonstrating error handling ---
    print("\n  --- Testing invalid amount (negative) ---")
    try:
        lunch.set_amount(-5)
    except ValueError as e:
        print(f"  Error caught: {e}")


if __name__ == "__main__":
    main()
