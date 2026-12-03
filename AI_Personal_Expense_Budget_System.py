
"""
AI-Assisted Personal Expense and Budget Management System
Python Programming Project 5
Category: AI-Infused Project 1

AI-assisted code development.
Synthetic financial data for educational purposes.
"""

import csv
from pathlib import Path
from decimal import Decimal, InvalidOperation
from datetime import date
from collections import defaultdict

OUTPUT_FOLDER = Path(__file__).resolve().parent

DATA_FILE = OUTPUT_FOLDER / "AI_Expense_Transactions.csv"

FIELDS = [
    "Transaction_ID",
    "Date",
    "Description",
    "Type",
    "Category",
    "Amount"
]

BUDGETS = {
    "Housing": Decimal("1000"),
    "Groceries": Decimal("350"),
    "Transport": Decimal("200"),
    "Utilities": Decimal("200"),
    "Entertainment": Decimal("150"),
    "Shopping": Decimal("200"),
    "Healthcare": Decimal("100"),
    "Other": Decimal("100")
}

CATEGORY_KEYWORDS = {
    "Housing": ["rent", "mortgage"],
    "Groceries": [
        "tesco", "aldi", "lidl",
        "supermarket", "groceries"
    ],
    "Transport": [
        "fuel", "train", "bus",
        "parking", "taxi"
    ],
    "Utilities": [
        "electricity", "water bill",
        "gas bill", "internet"
    ],
    "Entertainment": [
        "cinema", "netflix", "concert"
    ],
    "Shopping": [
        "clothes", "amazon", "shoes"
    ],
    "Healthcare": [
        "pharmacy", "dentist", "medical"
    ]
}


def money(value):
    return f"£{value:,.2f}"


def categorise(description, transaction_type):

    if transaction_type == "Income":
        return "Income"

    description = description.lower()

    for category, keywords in CATEGORY_KEYWORDS.items():

        if any(
            keyword in description
            for keyword in keywords
        ):
            return category

    return "Other"


def create_sample_data():

    samples = [
        ("2026-11-01", "Monthly salary", "Income", "3000"),
        ("2026-11-01", "Monthly rent", "Expense", "950"),
        ("2026-11-03", "Tesco groceries", "Expense", "120"),
        ("2026-11-04", "Train ticket", "Expense", "85"),
        ("2026-11-05", "Electricity bill", "Expense", "90"),
        ("2026-11-06", "Netflix subscription", "Expense", "15"),
        ("2026-11-08", "Amazon shopping", "Expense", "110"),
        ("2026-11-10", "Aldi groceries", "Expense", "140"),
        ("2026-11-12", "Fuel", "Expense", "75"),
        ("2026-11-14", "Internet bill", "Expense", "40"),
        ("2026-11-15", "Freelance income", "Income", "400"),
        ("2026-11-17", "Cinema tickets", "Expense", "35"),
        ("2026-11-19", "Pharmacy", "Expense", "45"),
        ("2026-11-21", "Lidl groceries", "Expense", "110"),
        ("2026-11-23", "Clothes", "Expense", "120"),
        ("2026-11-25", "Water bill", "Expense", "55"),
        ("2026-11-27", "Parking", "Expense", "25"),
        ("2026-11-28", "Miscellaneous", "Expense", "50")
    ]

    records = []

    for number, sample in enumerate(samples, 1):

        transaction_date, description, kind, amount = sample

        records.append({
            "Transaction_ID": f"T{number:03d}",
            "Date": transaction_date,
            "Description": description,
            "Type": kind,
            "Category": categorise(description, kind),
            "Amount": Decimal(amount)
        })

    return records


def write_csv(path, records, fields):

    temporary_path = path.with_suffix(".tmp")

    with temporary_path.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(records)

    temporary_path.replace(path)


def save_transactions(records):

    write_csv(DATA_FILE, records, FIELDS)


def load_transactions():

    if not DATA_FILE.exists():

        records = create_sample_data()
        save_transactions(records)

        print("Synthetic sample data created.")

        return records

    records = []

    with DATA_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:

        for row in csv.DictReader(file):

            row["Amount"] = Decimal(row["Amount"])
            records.append(row)

    return records


def view_transactions(records):

    print("\nTRANSACTION REGISTER")
    print("=" * 85)

    for row in records:

        print(
            f"{row['Transaction_ID']} | "
            f"{row['Date']} | "
            f"{row['Description']} | "
            f"{row['Type']} | "
            f"{row['Category']} | "
            f"{money(row['Amount'])}"
        )

    print(f"\nTotal transactions: {len(records)}")


def read_amount():

    while True:

        try:

            amount = Decimal(
                input("Enter amount: £").strip()
            )

            if (
                not amount.is_finite()
                or amount <= 0
                or amount > Decimal("1000000000")
            ):
                raise ValueError

            rounded = amount.quantize(Decimal("0.01"))

            if rounded != amount or rounded <= 0:
                raise ValueError

            return rounded

        except (InvalidOperation, ValueError):

            print(
                "Enter a positive amount "
                "with no more than two decimal places."
            )


def add_transaction(records, kind):

    while True:

        transaction_date = input(
            "Enter date (YYYY-MM-DD): "
        ).strip()

        try:

            transaction_date = date.fromisoformat(
                transaction_date
            ).isoformat()

            break

        except ValueError:

            print("Invalid date. Please try again.")

    description = input(
        "Enter description: "
    ).strip()

    if not description:

        print("Description cannot be empty.")
        return

    amount = read_amount()

    category = categorise(description, kind)

    next_id = max(
        (
            int(row["Transaction_ID"][1:])
            for row in records
        ),
        default=0
    ) + 1

    transaction = {
        "Transaction_ID": f"T{next_id:03d}",
        "Date": transaction_date,
        "Description": description,
        "Type": kind,
        "Category": category,
        "Amount": amount
    }

    updated_records = records + [transaction]

    save_transactions(updated_records)

    records.append(transaction)

    print("\nTransaction saved successfully.")
    print("Transaction ID:", transaction["Transaction_ID"])
    print("Assigned category:", category)
    print("Amount:", money(amount))


def get_month():

    while True:

        month = input(
            "Enter month (YYYY-MM): "
        ).strip()

        try:

            if len(month) != 7:
                raise ValueError

            parsed = date.fromisoformat(month + "-01")

            if parsed.strftime("%Y-%m") != month:
                raise ValueError

            return month

        except ValueError:

            print("Invalid month. Example: 2026-11")


def monthly_summary(records, month):

    selected = [
        row for row in records
        if row["Date"].startswith(month + "-")
    ]

    income = sum(
        (
            row["Amount"]
            for row in selected
            if row["Type"] == "Income"
        ),
        Decimal("0")
    )

    expenses = sum(
        (
            row["Amount"]
            for row in selected
            if row["Type"] == "Expense"
        ),
        Decimal("0")
    )

    balance = income - expenses

    savings_rate = (
        balance / income * 100
        if income > 0
        else None
    )

    return {
        "Month": month,
        "Transactions": len(selected),
        "Total_Income": income,
        "Total_Expenses": expenses,
        "Net_Balance": balance,
        "Savings_Rate": (
            savings_rate.quantize(Decimal("0.01"))
            if savings_rate is not None
            else "N/A"
        )
    }


def display_summary(records, month):

    summary = monthly_summary(records, month)

    print("\nMONTHLY FINANCIAL SUMMARY")
    print("=" * 50)

    print("Month:", month)
    print("Transactions:", summary["Transactions"])

    print(
        "Total income:",
        money(summary["Total_Income"])
    )

    print(
        "Total expenses:",
        money(summary["Total_Expenses"])
    )

    print(
        "Net balance:",
        money(summary["Net_Balance"])
    )

    rate = summary["Savings_Rate"]

    if rate == "N/A":

        print("Savings rate: N/A")

    else:

        print(f"Savings rate: {rate:.2f}%")

    if summary["Net_Balance"] < 0:

        print("ALERT: Expenses exceed income.")


def category_totals(records, month):

    totals = defaultdict(Decimal)

    for row in records:

        if (
            row["Type"] == "Expense"
            and row["Date"].startswith(month + "-")
        ):

            totals[row["Category"]] += row["Amount"]

    return totals


def budget_report(records, month):

    totals = category_totals(records, month)
    report = []

    for category, budget in BUDGETS.items():

        actual = totals[category]
        remaining = budget - actual

        utilisation = (
            actual / budget * 100
        ).quantize(Decimal("0.01"))

        if actual > budget:
            status = "OVER BUDGET"

        elif actual >= budget * Decimal("0.90"):
            status = "NEAR LIMIT"

        else:
            status = "WITHIN BUDGET"

        report.append({
            "Month": month,
            "Category": category,
            "Budget": budget,
            "Actual_Spending": actual,
            "Remaining_Budget": remaining,
            "Utilisation_Percent": utilisation,
            "Status": status
        })

    return report


def display_budget(records, month):

    report = budget_report(records, month)

    print("\nMONTHLY BUDGET REPORT")
    print("=" * 70)

    for row in report:

        print(
            f"{row['Category']:<15} "
            f"Budget: {money(row['Budget']):<12} "
            f"Actual: {money(row['Actual_Spending']):<12} "
            f"{row['Status']}"
        )

    total_budget = sum(
        row["Budget"] for row in report
    )

    total_spending = sum(
        row["Actual_Spending"] for row in report
    )

    print("\nTotal budget:", money(total_budget))
    print("Total spending:", money(total_spending))

    print(
        "Remaining budget:",
        money(total_budget - total_spending)
    )


def spending_alerts(records, month):

    print("\nAUTOMATED SPENDING ALERTS")
    print("=" * 50)

    alerts = [
        row for row in budget_report(records, month)
        if row["Status"] != "WITHIN BUDGET"
    ]

    if not alerts:

        print("No category budget alerts.")

    for row in alerts:

        print(
            f"{row['Category']}: "
            f"{row['Status']} | "
            f"{row['Utilisation_Percent']}% used"
        )

        if row["Remaining_Budget"] < 0:

            print(
                "Exceeded by:",
                money(-row["Remaining_Budget"])
            )

    summary = monthly_summary(records, month)

    if summary["Net_Balance"] < 0:

        print("WARNING: Monthly expenses exceed income.")


def validate_records(records):

    identifiers = set()

    for row in records:

        assert row["Transaction_ID"] not in identifiers

        identifiers.add(row["Transaction_ID"])

        date.fromisoformat(row["Date"])

        assert row["Description"].strip()

        assert row["Type"] in ("Income", "Expense")

        assert row["Amount"].is_finite()
        assert row["Amount"] > 0

        if row["Type"] == "Income":

            assert row["Category"] == "Income"

        else:

            assert row["Category"] in BUDGETS

    months = {
        row["Date"][:7] for row in records
    }

    for month in months:

        summary = monthly_summary(records, month)

        assert (
            summary["Total_Income"]
            - summary["Total_Expenses"]
            == summary["Net_Balance"]
        )

        assert (
            sum(category_totals(records, month).values())
            == summary["Total_Expenses"]
        )

    print("Transaction validation: PASSED")


def controlled_test():

    sample = create_sample_data()

    summary = monthly_summary(sample, "2026-11")

    print("\nCONTROLLED NUMERICAL TEST")

    expected_income = Decimal("3400")
    expected_expenses = Decimal("2065")
    expected_balance = Decimal("1335")

    print("Expected income:", money(expected_income))
    print("Actual income:", money(summary["Total_Income"]))

    print("Expected expenses:", money(expected_expenses))
    print("Actual expenses:", money(summary["Total_Expenses"]))

    print("Expected balance:", money(expected_balance))
    print("Actual balance:", money(summary["Net_Balance"]))

    assert len(sample) == 18

    assert summary["Total_Income"] == expected_income
    assert summary["Total_Expenses"] == expected_expenses
    assert summary["Net_Balance"] == expected_balance

    totals = category_totals(sample, "2026-11")

    assert totals["Groceries"] == Decimal("370")
    assert totals["Shopping"] == Decimal("230")

    assert categorise("Tesco groceries", "Expense") == "Groceries"
    assert categorise("Train ticket", "Expense") == "Transport"
    assert categorise("Monthly salary", "Income") == "Income"
    assert categorise("Unknown purchase", "Expense") == "Other"

    validate_records(sample)

    print("Controlled numerical test: PASSED")
    print("Category classification tests: PASSED")


def export_reports(records, month):

    summary = monthly_summary(records, month)
    report = budget_report(records, month)

    summary_path = (
        OUTPUT_FOLDER / "AI_Expense_Monthly_Summary.csv"
    )

    budget_path = (
        OUTPUT_FOLDER / "AI_Expense_Budget_Report.csv"
    )

    write_csv(
        summary_path,
        [summary],
        list(summary.keys())
    )

    write_csv(
        budget_path,
        report,
        list(report[0].keys())
    )

    print("\nCSV export completed successfully.")
    print("Saved:", DATA_FILE)
    print("Saved:", summary_path)
    print("Saved:", budget_path)


def main():

    records = load_transactions()

    print("=" * 60)
    print("AI-ASSISTED PERSONAL EXPENSE AND BUDGET")
    print("MANAGEMENT SYSTEM")
    print("=" * 60)

    print("Transactions loaded:", len(records))
    print("Data source: Synthetic educational records")
    print("Categorisation: Keyword-based rules")
    print("Development approach: AI-assisted programming")

    while True:

        print("\nMAIN MENU")
        print("1. View all transactions")
        print("2. Add income")
        print("3. Add expense")
        print("4. Monthly financial summary")
        print("5. Monthly budget report")
        print("6. Automated spending alerts")
        print("7. Run numerical validation")
        print("8. Export CSV reports")
        print("9. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            view_transactions(records)

        elif choice == "2":

            add_transaction(records, "Income")

        elif choice == "3":

            add_transaction(records, "Expense")

        elif choice == "4":

            display_summary(records, get_month())

        elif choice == "5":

            display_budget(records, get_month())

        elif choice == "6":

            spending_alerts(records, get_month())

        elif choice == "7":

            controlled_test()
            validate_records(records)

            print("\nALL VALIDATION TESTS PASSED")

        elif choice == "8":

            export_reports(records, get_month())

        elif choice == "9":

            print("\nThank you. Expense system closed.")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
