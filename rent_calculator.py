
from decimal import Decimal, InvalidOperation
import csv

def get_amount(message):
    while True:
        try:
            amount = Decimal(input(message))
            if not amount.is_finite() or amount < 0:
                print("Please enter a valid non-negative amount.")
                continue
            return int(amount * 100)
        except InvalidOperation:
            print("Invalid amount. Please try again.")


def get_flatmates():
    while True:
        try:
            count = int(input("Enter number of flatmates: "))
            if count > 0:
                return count
            print("Number of flatmates must be at least 1.")
        except ValueError:
            print("Please enter a valid whole number.")


def distribute(amount, members):
    # Divide money in paise to avoid rounding errors.
    share, remainder = divmod(amount, members)
    return [share + (1 if i < remainder else 0)
            for i in range(members)]


def format_money(amount):
    return f"Rs. {amount // 100}.{amount % 100:02d}"


def main():
    print("\n===== RENT CALCULATOR =====")

    members = get_flatmates()

    expenses = {
        "House Rent": get_amount("Enter monthly house rent: Rs. "),
        "Electricity": get_amount("Enter electricity bill: Rs. "),
        "Water": get_amount("Enter water bill: Rs. "),
        "Internet": get_amount("Enter internet bill: Rs. "),
        "Other Expenses": get_amount("Enter other shared expenses: Rs. ")
    }

    total = sum(expenses.values())

    shares = {name: distribute(amount, members)
              for name, amount in expenses.items()}

    print("\n===== MONTHLY EXPENSE SUMMARY =====")
    print("Number of flatmates:", members)
    print("Total expenses:", format_money(total))

    print("\n===== INDIVIDUAL PAYMENT DETAILS =====")

    for i in range(members):
        print(f"\nFlatmate {i + 1}:")

        for expense, amount in shares.items():
            print(f"{expense}: {format_money(amount[i])}")

        individual_total = sum(
            amount[i] for amount in shares.values()
        )
        print("Total to Pay:", format_money(individual_total))

    # Export payment details to CSV
    with open("rent_summary.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Flatmate"] + list(expenses.keys())
                        + ["Total to Pay"])

        for i in range(members):
            row = [f"Flatmate {i + 1}"]
            row.extend(shares[name][i] / 100
                       for name in expenses)
            row.append(
                sum(shares[name][i] for name in expenses) / 100
            )
            writer.writerow(row)

    print("\nSummary exported to rent_summary.csv")
    print("Thank you for using Rent Calculator!")


if __name__ == "__main__":
    main()
