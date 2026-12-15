
"""
FinTrack — Personal Budget & Expense Tracker
CMPSC 131 Final Project
"""

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


class Transaction:
    """Represents a single financial transaction."""

    def __init__(self, date: str, description: str, category: str, amount: float):
        self.date = date
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self) -> str:
        return self.date + "," + self.description + "," + self.category + "," + str(self.amount)

    def __str__(self) -> str:
        return self.date + " | " + self.description + " | " + self.category + " | $" + str(round(self.amount, 2))


class BudgetTracker:
    """Holds all transactions and budget limits."""

    def __init__(self):
        self.transactions = []
        self.budget_limits = {}

    # ---------- Loading data ----------

    def load_from_file(self, filename: str) -> None:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line != "":
                    parts = line.split(",")

                    date = parts[0]
                    description = parts[1]
                    category = parts[2]
                    amount = float(parts[3])

                    transaction = Transaction(date, description, category, amount)
                    self.transactions.append(transaction)

    def add_transaction(self, date: str, description: str, category: str, amount: float) -> None:
        transaction = Transaction(date, description, category, amount)
        self.transactions.append(transaction)

    # ---------- Category summary ----------

    def category_totals(self) -> dict:
        totals = {}

        for transaction in self.transactions:
            category = transaction.category

            if category not in totals:
                totals[category] = 0

            totals[category] = totals[category] + transaction.amount

        return totals

    def set_budget_limit(self, category: str, limit: float) -> None:
        self.budget_limits[category] = limit

    def print_category_summary(self) -> None:
        totals = self.category_totals()

        print("\nCategory Summary")

        for category in totals:
            amount = totals[category]
            print(category + ": $" + str(round(amount, 2)))

            if category in self.budget_limits:
                spent = amount * -1

                if spent > self.budget_limits[category]:
                    print("*** OVER BUDGET ***")

    # ---------- Monthly matrix ----------

    def build_monthly_matrix(self) -> tuple:
        categories = []

        for transaction in self.transactions:
            if transaction.category not in categories:
                categories.append(transaction.category)

        categories.sort()

        matrix = []

        for category in categories:
            row = []

            for month in range(12):
                row.append(0)

            matrix.append(row)

        for transaction in self.transactions:
            month = int(transaction.date[0:2]) - 1

            for i in range(len(categories)):
                if categories[i] == transaction.category:
                    matrix[i][month] = matrix[i][month] + transaction.amount

        return categories, matrix

    def print_monthly_matrix(self) -> None:
        categories, matrix = self.build_monthly_matrix()

        print("\nMonthly Spending Matrix")
        print("Category".ljust(15), end="")

        for month in MONTHS:
            print(month.rjust(10), end="")

        print()

        for i in range(len(categories)):
            print(categories[i].ljust(15), end="")

            for j in range(12):
                amount = round(matrix[i][j], 2)
                print(("$" + str(amount)).rjust(10), end="")

            print()

    # ---------- Two-pointer refund matching ----------

    def find_refund_matches(self) -> list:
        transactions = self.transactions.copy()
        transactions.sort(key=lambda transaction: transaction.amount)

        matches = []

        left = 0
        right = len(transactions) - 1

        while left < right:
            total = transactions[left].amount + transactions[right].amount

            if abs(total) < 0.01:
                matches.append((transactions[left], transactions[right]))
                left = left + 1
                right = right - 1

            elif total < 0:
                left = left + 1

            else:
                right = right - 1

        return matches

    # ---------- Recursive binary search by date ----------

    def find_transactions_by_date(self, target_date: str) -> list:
        transactions = self.transactions.copy()
        transactions.sort(key=lambda transaction: transaction.date)

        def binary_search(low, high):
            if low > high:
                return -1

            middle = (low + high) // 2

            if transactions[middle].date == target_date:
                return middle

            elif transactions[middle].date < target_date:
                return binary_search(middle + 1, high)

            else:
                return binary_search(low, middle - 1)

        index = binary_search(0, len(transactions) - 1)

        matches = []

        if index == -1:
            return matches

        left = index

        while left >= 0 and transactions[left].date == target_date:
            matches.append(transactions[left])
            left = left - 1

        right = index + 1

        while right < len(transactions) and transactions[right].date == target_date:
            matches.append(transactions[right])
            right = right + 1

        return matches

    # ---------- Export / save / load ----------

    def export_report(self, filename: str) -> None:
        with open(filename, "w") as file:
            totals = self.category_totals()

            file.write("Category Summary\n")

            for category in totals:
                file.write(category + ": $" + str(round(totals[category], 2)) + "\n")

            categories, matrix = self.build_monthly_matrix()

            file.write("\nMonthly Spending Matrix\n")

            for i in range(len(categories)):
                file.write(categories[i] + ": ")

                for j in range(12):
                    file.write(str(round(matrix[i][j], 2)) + " ")

                file.write("\n")

        print("Report exported successfully!")

    def save_session(self, filename: str) -> None:
        with open(filename, "w") as file:
            for transaction in self.transactions:
                file.write("TRANSACTION," + transaction.to_line() + "\n")

            for category in self.budget_limits:
                file.write("BUDGET," + category + "," +
                           str(self.budget_limits[category]) + "\n")

        print("Session saved successfully!")

    def load_session(self, filename: str) -> None:
        self.transactions = []
        self.budget_limits = {}

        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line != "":
                    parts = line.split(",")

                    if parts[0] == "TRANSACTION":
                        date = parts[1]
                        description = parts[2]
                        category = parts[3]
                        amount = float(parts[4])

                        transaction = Transaction(date, description, category, amount)
                        self.transactions.append(transaction)

                    elif parts[0] == "BUDGET":
                        category = parts[1]
                        limit = float(parts[2])
                        self.budget_limits[category] = limit

        print("Session loaded successfully!")


# ---------- Amount validation ----------

def get_valid_amount(prompt: str) -> float:
    while True:
        try:
            amount = float(input(prompt))
            return amount

        except ValueError:
            print("Please enter a valid number.")


# ---------- Main menu ----------

def main() -> None:
    tracker = BudgetTracker()

    while True:
        print("\n===== FinTrack Menu =====")
        print("1. Load transactions from file")
        print("2. View all transactions")
        print("3. Add a new transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set a budget limit")
        print("7. Find refund/purchase matches")
        print("8. Search for a transaction by date")
        print("9. Export report to file")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            filename = input("Enter filename (transactions.txt): ").strip()

            if filename == "":
                filename = "transactions.txt"

            try:
                tracker.load_from_file(filename)
                print("Transactions loaded successfully!")

            except FileNotFoundError:
                print("File not found. Check the filename and try again.")

        elif choice == "2":
            if len(tracker.transactions) == 0:
                print("No transactions loaded.")

            else:
                for transaction in tracker.transactions:
                    print(transaction)

        elif choice == "3":
            date = input("Enter date (MM/DD/YYYY): ")
            description = input("Enter description: ")
            category = input("Enter category: ")
            amount = get_valid_amount("Enter amount: ")

            tracker.add_transaction(date, description, category, amount)
            print("Transaction added!")

        elif choice == "4":
            tracker.print_category_summary()

        elif choice == "5":
            tracker.print_monthly_matrix()

        elif choice == "6":
            category = input("Enter category: ")
            limit = get_valid_amount("Enter budget limit: ")

            tracker.set_budget_limit(category, limit)
            print("Budget limit saved!")

        elif choice == "7":
            matches = tracker.find_refund_matches()

            if len(matches) == 0:
                print("No refund matches found.")

            else:
                for pair in matches:
                    print("\nPossible purchase/refund match:")
                    print(pair[0])
                    print(pair[1])

        elif choice == "8":
            target_date = input("Enter date (MM/DD/YYYY): ")
            matches = tracker.find_transactions_by_date(target_date)

            if len(matches) == 0:
                print("No transactions found.")

            else:
                for transaction in matches:
                    print(transaction)

        elif choice == "9":
            filename = input("Enter report filename: ")
            tracker.export_report(filename)

        elif choice == "10":
            filename = input("Enter save filename: ")
            tracker.save_session(filename)

        elif choice == "11":
            filename = input("Enter save filename: ")

            try:
                tracker.load_session(filename)

            except FileNotFoundError:
                print("Save file not found.")

        elif choice == "12":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
