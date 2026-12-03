"""
AI-Assisted Customer Feedback and Sentiment Analysis System
Python Programming Project 6
Category: AI-Infused Project 2
Development date: 1 December 2026

AI-assisted programming with human verification.
Synthetic customer feedback for educational purposes.
"""

import csv
import re
from pathlib import Path
from collections import Counter
from datetime import date

OUTPUT_FOLDER = Path(__file__).resolve().parent

DATA_FILE = OUTPUT_FOLDER / "AI_Customer_Feedback_Data.csv"
SUMMARY_FILE = OUTPUT_FOLDER / "AI_Sentiment_Summary.csv"
DEPARTMENT_FILE = OUTPUT_FOLDER / "AI_Department_Sentiment_Report.csv"

FIELDS = [
    "Feedback_ID",
    "Date",
    "Department",
    "Feedback",
    "Score",
    "Sentiment"
]

DEPARTMENTS = [
    "Customer Service",
    "Delivery",
    "Product Quality",
    "Billing"
]

SENTIMENTS = ["Positive", "Negative", "Neutral"]

POSITIVE_WORDS = {
    "excellent", "good", "great", "helpful",
    "friendly", "fast", "amazing", "satisfied",
    "happy", "professional", "perfect",
    "recommend", "easy", "quick", "reliable"
}

NEGATIVE_WORDS = {
    "bad", "poor", "terrible", "slow",
    "rude", "broken", "unhappy", "disappointed",
    "late", "damaged", "difficult", "awful",
    "incorrect", "expensive", "unhelpful"
}

NEGATIONS = {"not", "never", "no"}


def analyse_sentiment(feedback):

    words = re.findall(r"[a-z]+", feedback.lower())
    score = 0

    for index, word in enumerate(words):

        value = 0

        if word in POSITIVE_WORDS:
            value = 1

        elif word in NEGATIVE_WORDS:
            value = -1

        if index > 0 and words[index - 1] in NEGATIONS:
            value = -value

        score += value

    if score > 0:
        sentiment = "Positive"

    elif score < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return score, sentiment


def create_record(number, feedback_date, department, feedback):

    score, sentiment = analyse_sentiment(feedback)

    return {
        "Feedback_ID": f"F{number:03d}",
        "Date": feedback_date,
        "Department": department,
        "Feedback": feedback,
        "Score": score,
        "Sentiment": sentiment
    }


def create_sample_data():

    samples = [
        ("Customer Service", "Excellent and helpful service"),
        ("Customer Service", "Friendly professional staff"),
        ("Customer Service", "Rude and unhelpful staff"),
        ("Customer Service", "I contacted the support team"),
        ("Customer Service", "Great customer service"),
        ("Delivery", "Fast and reliable delivery"),
        ("Delivery", "Late and slow delivery"),
        ("Delivery", "The parcel arrived today"),
        ("Delivery", "Quick delivery excellent service"),
        ("Delivery", "Terrible delivery experience"),
        ("Product Quality", "Amazing product quality"),
        ("Product Quality", "Broken and damaged product"),
        ("Product Quality", "The product is blue"),
        ("Product Quality", "Good quality happy customer"),
        ("Product Quality", "Poor product quality"),
        ("Billing", "Easy payment process"),
        ("Billing", "Incorrect and expensive bill"),
        ("Billing", "The invoice was received"),
        ("Billing", "Excellent billing support"),
        ("Billing", "The payment was made yesterday")
    ]

    records = []

    for number, (department, feedback) in enumerate(samples, 1):

        records.append(
            create_record(
                number,
                "2026-11-30",
                department,
                feedback
            )
        )

    return records


def write_csv(filename, rows, fields):

    temporary_file = filename.with_suffix(".tmp")

    with temporary_file.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    temporary_file.replace(filename)


def save_records(records):

    write_csv(DATA_FILE, records, FIELDS)


def load_records():

    if not DATA_FILE.exists():

        records = create_sample_data()
        save_records(records)

        print("Synthetic feedback dataset created.")

        return records

    with DATA_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        if reader.fieldnames != FIELDS:
            raise ValueError("Unexpected CSV columns.")

        records = list(reader)

    for record in records:
        record["Score"] = int(record["Score"])

    return records


def view_feedback(records):

    print("\nCUSTOMER FEEDBACK RECORDS")
    print("=" * 65)

    for record in records:

        print(
            f'{record["Feedback_ID"]} | '
            f'{record["Department"]} | '
            f'{record["Sentiment"]} | '
            f'Score: {record["Score"]}'
        )

        print(f'Feedback: {record["Feedback"]}')
        print("-" * 65)

    print(f"Total feedback records: {len(records)}")


def add_feedback(records):

    print("\nADD CUSTOMER FEEDBACK")

    for number, department in enumerate(DEPARTMENTS, 1):
        print(f"{number}. {department}")

    choice = input("Select department: ").strip()

    if choice not in {"1", "2", "3", "4"}:

        print("Invalid department.")
        return

    department = DEPARTMENTS[int(choice) - 1]

    feedback = input("Enter customer feedback: ").strip()

    if not feedback:

        print("Feedback cannot be empty.")
        return

    next_number = max(
        (int(record["Feedback_ID"][1:]) for record in records),
        default=0
    ) + 1

    record = create_record(
        next_number,
        date.today().isoformat(),
        department,
        feedback
    )

    updated_records = records + [record]

    save_records(updated_records)

    records.append(record)

    print("\nFeedback saved successfully.")
    print(f'Feedback ID: {record["Feedback_ID"]}')
    print(f'Sentiment: {record["Sentiment"]}')
    print(f'Sentiment score: {record["Score"]}')


def sentiment_counts(records):

    counts = Counter(
        record["Sentiment"] for record in records
    )

    return {
        sentiment: counts[sentiment]
        for sentiment in SENTIMENTS
    }


def percentage(count, total):

    if total == 0:
        return 0.0

    return count / total * 100


def sentiment_summary(records):

    counts = sentiment_counts(records)
    total = len(records)

    rows = []

    for sentiment in SENTIMENTS:

        count = counts[sentiment]

        rows.append({
            "Sentiment": sentiment,
            "Count": count,
            "Percentage": round(
                percentage(count, total), 2
            )
        })

    return rows


def show_summary(records):

    print("\nOVERALL SENTIMENT SUMMARY")
    print("=" * 55)

    print(f"Total feedback: {len(records)}")

    for row in sentiment_summary(records):

        print(
            f'{row["Sentiment"]:<12}'
            f'{row["Count"]:>5} | '
            f'{row["Percentage"]:.2f}%'
        )


def department_summary(records):

    rows = []

    for department in DEPARTMENTS:

        selected = [
            record for record in records
            if record["Department"] == department
        ]

        counts = sentiment_counts(selected)
        total = len(selected)

        rows.append({
            "Department": department,
            "Total": total,
            "Positive": counts["Positive"],
            "Negative": counts["Negative"],
            "Neutral": counts["Neutral"],
            "Positive_Rate": round(
                percentage(counts["Positive"], total), 2
            ),
            "Negative_Rate": round(
                percentage(counts["Negative"], total), 2
            )
        })

    return rows


def show_department_summary(records):

    print("\nDEPARTMENT SENTIMENT REPORT")
    print("=" * 70)

    for row in department_summary(records):

        print(f'\nDepartment: {row["Department"]}')
        print(f'Total feedback: {row["Total"]}')
        print(f'Positive: {row["Positive"]}')
        print(f'Negative: {row["Negative"]}')
        print(f'Neutral: {row["Neutral"]}')
        print(f'Positive rate: {row["Positive_Rate"]:.2f}%')
        print(f'Negative rate: {row["Negative_Rate"]:.2f}%')


def show_negative_feedback(records):

    print("\nNEGATIVE FEEDBACK REVIEW")
    print("=" * 65)

    negative_records = [
        record for record in records
        if record["Sentiment"] == "Negative"
    ]

    if not negative_records:

        print("No negative feedback found.")
        return

    for record in negative_records:

        print(
            f'{record["Feedback_ID"]} | '
            f'{record["Department"]}'
        )

        print(record["Feedback"])
        print("-" * 65)

    print(f"Total negative feedback: {len(negative_records)}")

    counts = Counter(
        record["Department"]
        for record in negative_records
    )

    highest = max(counts.values())

    priority_departments = [
        department
        for department, count in counts.items()
        if count == highest
    ]

    print(
        "Departments with most negative feedback: "
        + ", ".join(priority_departments)
    )


def classify_custom_text():

    print("\nCUSTOM SENTIMENT CLASSIFICATION")

    feedback = input("Enter feedback text: ").strip()

    if not feedback:

        print("Feedback cannot be empty.")
        return

    score, sentiment = analyse_sentiment(feedback)

    print(f"Sentiment score: {score}")
    print(f"Classification: {sentiment}")
    print("This test does not modify the dataset.")


def validate_records(records):

    identifiers = set()

    for record in records:

        identifier = record["Feedback_ID"]

        assert identifier not in identifiers
        identifiers.add(identifier)

        assert record["Department"] in DEPARTMENTS
        assert record["Sentiment"] in SENTIMENTS
        assert record["Feedback"].strip()

        date.fromisoformat(record["Date"])

        score, sentiment = analyse_sentiment(
            record["Feedback"]
        )

        assert score == record["Score"]
        assert sentiment == record["Sentiment"]

    counts = sentiment_counts(records)

    assert sum(counts.values()) == len(records)

    department_rows = department_summary(records)

    assert sum(
        row["Total"] for row in department_rows
    ) == len(records)

    print("Transaction and aggregation validation: PASSED")


def controlled_test():

    print("\nCONTROLLED NUMERICAL VALIDATION")
    print("=" * 60)

    sample = create_sample_data()

    counts = sentiment_counts(sample)

    expected = {
        "Positive": 9,
        "Negative": 6,
        "Neutral": 5
    }

    assert len(sample) == 20

    for sentiment in SENTIMENTS:

        print(
            f"{sentiment}: "
            f"Expected {expected[sentiment]}, "
            f"Actual {counts[sentiment]}"
        )

        assert counts[sentiment] == expected[sentiment]

    assert percentage(counts["Positive"], 20) == 45
    assert percentage(counts["Negative"], 20) == 30
    assert percentage(counts["Neutral"], 20) == 25

    print("Controlled numerical validation: PASSED")

    test_cases = [
        ("Excellent service", "Positive"),
        ("Terrible service", "Negative"),
        ("The parcel arrived", "Neutral"),
        ("Not good", "Negative"),
        ("Not bad", "Positive"),
        ("Good but slow", "Neutral"),
        ("GOOD!", "Positive"),
        ("The package is blue", "Neutral")
    ]

    for feedback, expected_sentiment in test_cases:

        score, actual = analyse_sentiment(feedback)

        assert actual == expected_sentiment

        print(
            f"{feedback}: {actual} - PASSED"
        )

    print("Sentiment classification tests: PASSED")

    validate_records(sample)


def export_reports(records):

    summary = sentiment_summary(records)

    write_csv(
        SUMMARY_FILE,
        summary,
        ["Sentiment", "Count", "Percentage"]
    )

    department_rows = department_summary(records)

    write_csv(
        DEPARTMENT_FILE,
        department_rows,
        [
            "Department",
            "Total",
            "Positive",
            "Negative",
            "Neutral",
            "Positive_Rate",
            "Negative_Rate"
        ]
    )

    print("\nCSV reports exported successfully.")
    print(f"Summary: {SUMMARY_FILE}")
    print(f"Department report: {DEPARTMENT_FILE}")


def show_menu():

    print("\nMAIN MENU")
    print("1. View all customer feedback")
    print("2. Add customer feedback")
    print("3. Overall sentiment summary")
    print("4. Department sentiment report")
    print("5. Negative feedback review")
    print("6. Classify custom feedback text")
    print("7. Run numerical validation")
    print("8. Export CSV reports")
    print("9. Exit")


def main():

    print("=" * 65)
    print("AI-ASSISTED CUSTOMER FEEDBACK SYSTEM")
    print("=" * 65)

    print("Python Programming Project 6")
    print("Category: AI-Infused Project 2")
    print("Method: Keyword-based sentiment classification")
    print("Development approach: AI-assisted programming")

    try:

        records = load_records()

    except (OSError, ValueError, KeyError) as error:

        print(f"Unable to load dataset: {error}")
        return

    print(f"Feedback records loaded: {len(records)}")

    while True:

        show_menu()

        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":
                view_feedback(records)

            elif choice == "2":
                add_feedback(records)

            elif choice == "3":
                show_summary(records)

            elif choice == "4":
                show_department_summary(records)

            elif choice == "5":
                show_negative_feedback(records)

            elif choice == "6":
                classify_custom_text()

            elif choice == "7":

                controlled_test()
                validate_records(records)

                print("\nALL VALIDATION TESTS PASSED")

            elif choice == "8":
                export_reports(records)

            elif choice == "9":

                print("Thank you. Feedback system closed.")
                break

            else:

                print("Invalid choice. Please try again.")

        except AssertionError:

            print("VALIDATION FAILED. Review the test results.")

        except (OSError, ValueError) as error:

            print(f"Operation failed: {error}")


if __name__ == "__main__":
    main()