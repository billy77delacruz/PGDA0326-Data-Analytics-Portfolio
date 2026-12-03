
"""
Retail Inventory Demand and Replenishment Simulation System
Python Programming Project 4
Category: Simulation Prototype 2
"""

import csv
import random
from pathlib import Path
from statistics import mean

OUTPUT_FOLDER = Path(__file__).resolve().parent

RANDOM_SEED = 42
SIMULATION_DAYS = 90
INITIAL_STOCK = 100
LEAD_TIME = 3

UNIT_COST = 10.00
SELLING_PRICE = 18.00
HOLDING_COST = 0.10
ORDER_COST = 25.00
SHORTAGE_COST = 5.00

STRATEGIES = {
    "1": {
        "Name": "Lean Inventory",
        "Reorder_Level": 30,
        "Order_Quantity": 60
    },
    "2": {
        "Name": "Balanced Inventory",
        "Reorder_Level": 60,
        "Order_Quantity": 100
    },
    "3": {
        "Name": "High Availability",
        "Reorder_Level": 100,
        "Order_Quantity": 150
    }
}


def generate_demand():
    rng = random.Random(RANDOM_SEED)
    demand = []

    for day in range(1, SIMULATION_DAYS + 1):
        daily_demand = max(
            0, round(rng.gauss(20, 6))
        )
        demand.append(daily_demand)

    return demand


def simulate_inventory(demand, strategy,
                       initial_stock=INITIAL_STOCK,
                       lead_time=LEAD_TIME):

    stock = initial_stock
    pending_orders = []
    results = []

    reorder_level = strategy["Reorder_Level"]
    order_quantity = strategy["Order_Quantity"]

    for day, daily_demand in enumerate(demand, 1):

        opening_stock = stock

        received = sum(
            quantity
            for arrival_day, quantity in pending_orders
            if arrival_day == day
        )

        pending_orders = [
            (arrival_day, quantity)
            for arrival_day, quantity in pending_orders
            if arrival_day > day
        ]

        stock += received

        sales = min(stock, daily_demand)
        lost_sales = daily_demand - sales

        stock -= sales

        outstanding = sum(
            quantity
            for _, quantity in pending_orders
        )

        inventory_position = stock + outstanding
        ordered = 0

        if inventory_position <= reorder_level:
            ordered = order_quantity

            pending_orders.append(
                (day + lead_time, ordered)
            )

        outstanding = sum(
            quantity
            for _, quantity in pending_orders
        )

        revenue = sales * SELLING_PRICE
        cost_of_sales = sales * UNIT_COST
        holding = stock * HOLDING_COST
        ordering = ORDER_COST if ordered else 0
        shortage = lost_sales * SHORTAGE_COST

        operating_cost = (
            holding + ordering + shortage
        )

        adjusted_profit = (
            revenue - cost_of_sales - operating_cost
        )

        results.append({
            "Strategy": strategy["Name"],
            "Day": day,
            "Opening_Stock": opening_stock,
            "Stock_Received": received,
            "Customer_Demand": daily_demand,
            "Units_Sold": sales,
            "Lost_Sales": lost_sales,
            "Closing_Stock": stock,
            "Quantity_Ordered": ordered,
            "Outstanding_Orders": outstanding,
            "Revenue": round(revenue, 2),
            "Cost_of_Sales": round(cost_of_sales, 2),
            "Holding_Cost": round(holding, 2),
            "Ordering_Cost": round(ordering, 2),
            "Shortage_Cost": round(shortage, 2),
            "Operating_Cost": round(operating_cost, 2),
            "Adjusted_Profit": round(adjusted_profit, 2)
        })

    return results


def calculate_summary(results):

    total_demand = sum(
        row["Customer_Demand"] for row in results
    )

    total_sales = sum(
        row["Units_Sold"] for row in results
    )

    lost_sales = sum(
        row["Lost_Sales"] for row in results
    )

    fill_rate = (
        total_sales / total_demand * 100
        if total_demand else 100
    )

    return {
        "Strategy": results[0]["Strategy"],
        "Simulation_Days": len(results),
        "Total_Demand": total_demand,
        "Units_Sold": total_sales,
        "Lost_Sales": lost_sales,
        "Demand_Fill_Rate": round(fill_rate, 2),
        "Stockout_Days": sum(
            row["Lost_Sales"] > 0 for row in results
        ),
        "Average_Closing_Stock": round(mean(
            row["Closing_Stock"] for row in results
        ), 2),
        "Replenishment_Orders": sum(
            row["Quantity_Ordered"] > 0
            for row in results
        ),
        "Total_Units_Received": sum(
            row["Stock_Received"] for row in results
        ),
        "Final_Stock": results[-1]["Closing_Stock"],
        "Final_Outstanding_Orders":
            results[-1]["Outstanding_Orders"],
        "Total_Revenue": round(sum(
            row["Revenue"] for row in results
        ), 2),
        "Total_Holding_Cost": round(sum(
            row["Holding_Cost"] for row in results
        ), 2),
        "Total_Ordering_Cost": round(sum(
            row["Ordering_Cost"] for row in results
        ), 2),
        "Total_Shortage_Cost": round(sum(
            row["Shortage_Cost"] for row in results
        ), 2),
        "Total_Operating_Cost": round(sum(
            row["Operating_Cost"] for row in results
        ), 2),
        "Total_Adjusted_Profit": round(sum(
            row["Adjusted_Profit"] for row in results
        ), 2)
    }


def display_summary(summary):

    print("\n" + "=" * 55)
    print(summary["Strategy"].upper())
    print("=" * 55)

    money_fields = {
        "Total_Revenue",
        "Total_Holding_Cost",
        "Total_Ordering_Cost",
        "Total_Shortage_Cost",
        "Total_Operating_Cost",
        "Total_Adjusted_Profit"
    }

    for key, value in summary.items():

        if key == "Strategy":
            continue

        label = key.replace("_", " ")

        if key in money_fields:
            print(f"{label}: £{value:,.2f}")

        elif key == "Demand_Fill_Rate":
            print(f"{label}: {value:.2f}%")

        else:
            print(f"{label}: {value}")


def validate_results(demand, results,
                     initial_stock=INITIAL_STOCK):

    assert len(demand) == len(results)

    previous_stock = initial_stock
    total_received = 0
    total_sold = 0
    total_ordered = 0

    for expected_demand, row in zip(demand, results):

        assert row["Customer_Demand"] == expected_demand

        assert row["Opening_Stock"] == previous_stock

        assert row["Closing_Stock"] >= 0

        assert row["Units_Sold"] >= 0

        assert row["Lost_Sales"] >= 0

        assert (
            row["Units_Sold"] + row["Lost_Sales"]
            == row["Customer_Demand"]
        )

        assert (
            row["Opening_Stock"]
            + row["Stock_Received"]
            - row["Units_Sold"]
            == row["Closing_Stock"]
        )

        expected_profit = (
            row["Revenue"]
            - row["Cost_of_Sales"]
            - row["Operating_Cost"]
        )

        assert abs(
            expected_profit - row["Adjusted_Profit"]
        ) < 0.01

        total_received += row["Stock_Received"]
        total_sold += row["Units_Sold"]
        total_ordered += row["Quantity_Ordered"]

        assert (
            total_ordered - total_received
            == row["Outstanding_Orders"]
        )

        previous_stock = row["Closing_Stock"]

    assert (
        initial_stock + total_received - total_sold
        == results[-1]["Closing_Stock"]
    )

    summary = calculate_summary(results)

    assert 0 <= summary["Demand_Fill_Rate"] <= 100

    print(
        f"{summary['Strategy']}: "
        "NUMERICAL VALIDATION PASSED"
    )


def controlled_test():

    test_demand = [6, 8, 3, 4]

    test_strategy = {
        "Name": "Controlled Test",
        "Reorder_Level": 5,
        "Order_Quantity": 10
    }

    results = simulate_inventory(
        test_demand,
        test_strategy,
        initial_stock=10,
        lead_time=2
    )

    expected_stock = [4, 0, 7, 3]
    expected_lost_sales = [0, 4, 0, 0]
    expected_received = [0, 0, 10, 0]

    actual_stock = [
        row["Closing_Stock"] for row in results
    ]

    actual_lost_sales = [
        row["Lost_Sales"] for row in results
    ]

    actual_received = [
        row["Stock_Received"] for row in results
    ]

    print("\nCONTROLLED SIMULATION TEST")
    print("Expected stock:", expected_stock)
    print("Actual stock:  ", actual_stock)

    print("Expected lost sales:", expected_lost_sales)
    print("Actual lost sales:  ", actual_lost_sales)

    print("Expected receipts:", expected_received)
    print("Actual receipts:  ", actual_received)

    assert actual_stock == expected_stock
    assert actual_lost_sales == expected_lost_sales
    assert actual_received == expected_received

    validate_results(
        test_demand, results, initial_stock=10
    )

    print("CONTROLLED TEST PASSED")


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
        writer.writerows(records)

    print(f"CSV saved: {path}")


def compare_strategies(demand, save=False):

    summaries = []
    all_results = []

    for strategy in STRATEGIES.values():

        results = simulate_inventory(
            demand, strategy
        )

        summaries.append(
            calculate_summary(results)
        )

        all_results.extend(results)

    print("\nINVENTORY STRATEGY COMPARISON")
    print("=" * 76)

    print(
        f"{'Strategy':<20}"
        f"{'Fill Rate':<12}"
        f"{'Lost Sales':<12}"
        f"{'Adj. Profit':<18}"
    )

    for summary in summaries:

        print(
            f"{summary['Strategy']:<20}"
            f"{summary['Demand_Fill_Rate']:<12.2f}"
            f"{summary['Lost_Sales']:<12}"
            f"£{summary['Total_Adjusted_Profit']:,.2f}"
        )

    best_profit = max(
        summaries,
        key=lambda row: row["Total_Adjusted_Profit"]
    )

    best_service = max(
        summaries,
        key=lambda row: row["Demand_Fill_Rate"]
    )

    print(
        "\nHighest adjusted profit:",
        best_profit["Strategy"]
    )

    print(
        "Highest demand fill rate:",
        best_service["Strategy"]
    )

    if save:

        export_csv(
            "Inventory_Demand_Simulation_Results.csv",
            all_results
        )

        export_csv(
            "Inventory_Strategy_Summary.csv",
            summaries
        )

    return summaries


def main():

    demand = generate_demand()

    print("=" * 60)
    print("RETAIL INVENTORY DEMAND AND REPLENISHMENT")
    print("SIMULATION SYSTEM")
    print("=" * 60)

    print(f"Simulation days: {SIMULATION_DAYS}")
    print(f"Initial stock: {INITIAL_STOCK} units")
    print(f"Supplier lead time: {LEAD_TIME} days")
    print(f"Random seed: {RANDOM_SEED}")
    print(f"Total simulated demand: {sum(demand)}")
    print(f"Average daily demand: {mean(demand):.2f}")

    while True:

        print("\nMAIN MENU")
        print("1. Simulate Lean Inventory")
        print("2. Simulate Balanced Inventory")
        print("3. Simulate High Availability")
        print("4. Compare all three strategies")
        print("5. Run numerical validation")
        print("6. Export simulation results to CSV")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice in STRATEGIES:

            results = simulate_inventory(
                demand, STRATEGIES[choice]
            )

            display_summary(
                calculate_summary(results)
            )

        elif choice == "4":

            compare_strategies(demand)

        elif choice == "5":

            controlled_test()

            for strategy in STRATEGIES.values():

                results = simulate_inventory(
                    demand, strategy
                )

                validate_results(demand, results)

            print("\nALL VALIDATION TESTS PASSED")

        elif choice == "6":

            compare_strategies(demand, save=True)

            print("\nCSV export completed successfully.")

        elif choice == "7":

            print("\nThank you. Simulation system closed.")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
