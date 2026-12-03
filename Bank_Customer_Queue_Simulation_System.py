
"""
Bank Customer Queue Simulation System
Python Programming Project 3
Category: Simulation Prototype
"""

import csv
import random
from pathlib import Path
from statistics import mean

OUTPUT_FOLDER = Path(__file__).resolve().parent
RANDOM_SEED = 42


def generate_customers(number=100, arrival_mean=3,
                       service_mean=5):
    rng = random.Random(RANDOM_SEED)
    customers = []
    arrival = 0.0

    for customer_id in range(1, number + 1):
        arrival += rng.expovariate(1 / arrival_mean)
        service = rng.expovariate(1 / service_mean)

        customers.append({
            "Customer_ID": customer_id,
            "Arrival_Time": arrival,
            "Service_Duration": service
        })

    return customers


def simulate_queue(customers, teller_count):
    available = [0.0] * teller_count
    results = []

    for customer in customers:
        arrival = customer["Arrival_Time"]
        service = customer["Service_Duration"]

        teller = min(
            range(teller_count),
            key=lambda i: available[i]
        )

        start = max(arrival, available[teller])
        waiting = start - arrival
        finish = start + service

        available[teller] = finish

        results.append({
            "Customer_ID": customer["Customer_ID"],
            "Teller": teller + 1,
            "Arrival_Time": arrival,
            "Service_Start": start,
            "Service_Duration": service,
            "Waiting_Time": waiting,
            "Departure_Time": finish,
            "Time_In_System": finish - arrival
        })

    return results


def maximum_queue_length(results):
    events = []

    for row in results:
        if row["Waiting_Time"] > 0:
            events.append((row["Arrival_Time"], 1))
            events.append((row["Service_Start"], -1))

    events.sort(key=lambda event: (event[0], event[1]))

    queue = 0
    maximum = 0

    for _, change in events:
        queue += change
        maximum = max(maximum, queue)

    return maximum


def calculate_summary(results, teller_count):
    total_time = max(
        row["Departure_Time"] for row in results
    )

    total_service = sum(
        row["Service_Duration"] for row in results
    )

    waiting_times = [
        row["Waiting_Time"] for row in results
    ]

    return {
        "Tellers": teller_count,
        "Customers": len(results),
        "Average_Wait": mean(waiting_times),
        "Maximum_Wait": max(waiting_times),
        "Average_Service": mean(
            row["Service_Duration"] for row in results
        ),
        "Average_Time_In_System": mean(
            row["Time_In_System"] for row in results
        ),
        "Maximum_Queue": maximum_queue_length(results),
        "Customers_Waiting": sum(
            wait > 0 for wait in waiting_times
        ),
        "Utilisation_Percent": (
            total_service / (total_time * teller_count)
        ) * 100,
        "Simulation_Duration": total_time
    }


def display_summary(summary):
    print("\n" + "=" * 52)
    print(f"SIMULATION WITH {summary['Tellers']} TELLER(S)")
    print("=" * 52)

    print(f"Customers served: {summary['Customers']}")
    print(
        f"Average waiting time: "
        f"{summary['Average_Wait']:.2f} minutes"
    )
    print(
        f"Maximum waiting time: "
        f"{summary['Maximum_Wait']:.2f} minutes"
    )
    print(
        f"Average service time: "
        f"{summary['Average_Service']:.2f} minutes"
    )
    print(
        f"Average time in system: "
        f"{summary['Average_Time_In_System']:.2f} minutes"
    )
    print(
        f"Maximum queue length: "
        f"{summary['Maximum_Queue']}"
    )
    print(
        f"Customers who waited: "
        f"{summary['Customers_Waiting']}"
    )
    print(
        f"Teller utilisation: "
        f"{summary['Utilisation_Percent']:.2f}%"
    )
    print(
        f"Simulation duration: "
        f"{summary['Simulation_Duration']:.2f} minutes"
    )


def validate_results(customers, results, teller_count):
    assert len(customers) == len(results)

    assert len({
        row["Customer_ID"] for row in results
    }) == len(customers)

    teller_finish = [0.0] * teller_count

    for customer, row in zip(customers, results):
        assert row["Customer_ID"] == customer["Customer_ID"]
        assert row["Arrival_Time"] == customer["Arrival_Time"]
        assert row["Service_Duration"] == customer["Service_Duration"]

        assert row["Waiting_Time"] >= 0
        assert row["Service_Start"] >= row["Arrival_Time"]
        assert row["Departure_Time"] >= row["Service_Start"]

        assert abs(
            row["Time_In_System"]
            - row["Waiting_Time"]
            - row["Service_Duration"]
        ) < 0.000001

        teller = row["Teller"] - 1
        assert 0 <= teller < teller_count
        assert row["Service_Start"] >= teller_finish[teller]

        teller_finish[teller] = row["Departure_Time"]

    summary = calculate_summary(results, teller_count)

    assert 0 <= summary["Utilisation_Percent"] <= 100.000001

    print("\nNumerical validation: PASSED")


def run_controlled_test():
    customers = [
        {
            "Customer_ID": 1,
            "Arrival_Time": 0,
            "Service_Duration": 5
        },
        {
            "Customer_ID": 2,
            "Arrival_Time": 2,
            "Service_Duration": 4
        },
        {
            "Customer_ID": 3,
            "Arrival_Time": 4,
            "Service_Duration": 3
        }
    ]

    results = simulate_queue(customers, 1)

    expected = [0, 3, 5]
    actual = [row["Waiting_Time"] for row in results]

    print("\nCONTROLLED SIMULATION TEST")
    print("Expected waiting times:", expected)
    print("Actual waiting times:  ", actual)

    assert actual == expected
    assert maximum_queue_length(results) == 2

    validate_results(customers, results, 1)

    print("Controlled test: PASSED")


def export_csv(filename, records):
    path = OUTPUT_FOLDER / filename

    with path.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(records[0].keys())
        )

        writer.writeheader()

        for row in records:
            writer.writerow({
                key: round(value, 6)
                if isinstance(value, float)
                else value
                for key, value in row.items()
            })

    print(f"CSV saved: {path}")


def compare_scenarios(customers, save=False):
    summaries = []
    all_results = []

    for teller_count in (1, 2, 3):
        results = simulate_queue(
            customers, teller_count
        )

        summary = calculate_summary(
            results, teller_count
        )

        summaries.append(summary)

        for row in results:
            all_results.append({
                "Scenario_Tellers": teller_count,
                **row
            })

    print("\nBANK TELLER SCENARIO COMPARISON")
    print("=" * 65)

    print(
        f"{'Tellers':<10}"
        f"{'Avg Wait':<15}"
        f"{'Max Queue':<15}"
        f"{'Utilisation':<15}"
    )

    for summary in summaries:
        print(
            f"{summary['Tellers']:<10}"
            f"{summary['Average_Wait']:<15.2f}"
            f"{summary['Maximum_Queue']:<15}"
            f"{summary['Utilisation_Percent']:.2f}%"
        )

    baseline = summaries[0]["Average_Wait"]

    if baseline > 0:
        reduction = (
            (baseline - summaries[2]["Average_Wait"])
            / baseline
        ) * 100

        print(
            f"\nWaiting time reduction with three "
            f"tellers: {reduction:.2f}%"
        )

    if save:
        export_csv(
            "Bank_Queue_Simulation_Results.csv",
            all_results
        )

        export_csv(
            "Bank_Queue_Scenario_Summary.csv",
            summaries
        )

    return summaries


def main():
    customers = generate_customers()

    print("=" * 52)
    print("BANK CUSTOMER QUEUE SIMULATION SYSTEM")
    print("=" * 52)

    print("Simulated customers: 100")
    print("Mean arrival interval: 3 minutes")
    print("Mean service duration: 5 minutes")
    print("Random seed: 42")
    print("Queue discipline: First Come, First Served")

    while True:
        print("\nMAIN MENU")
        print("1. Simulate one bank teller")
        print("2. Simulate two bank tellers")
        print("3. Simulate three bank tellers")
        print("4. Compare all three scenarios")
        print("5. Run numerical validation")
        print("6. Export simulation results to CSV")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice in ("1", "2", "3"):
            teller_count = int(choice)

            results = simulate_queue(
                customers, teller_count
            )

            summary = calculate_summary(
                results, teller_count
            )

            display_summary(summary)

        elif choice == "4":
            compare_scenarios(customers)

        elif choice == "5":
            run_controlled_test()

            for teller_count in (1, 2, 3):
                print(f"\nTesting {teller_count} teller(s)")

                results = simulate_queue(
                    customers, teller_count
                )

                validate_results(
                    customers,
                    results,
                    teller_count
                )

            print("\nALL VALIDATION TESTS PASSED")

        elif choice == "6":
            compare_scenarios(customers, save=True)
            print("\nCSV export completed successfully.")

        elif choice == "7":
            print("\nThank you. Simulation system closed.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
