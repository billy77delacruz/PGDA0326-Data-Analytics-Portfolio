# Employee Salary Management System
# Python Project 1 - ERP Prototype

import csv
from pathlib import Path

# New synthetic employee dataset
employees = []

departments = ["HR", "Finance", "IT", "Sales", "Operations"]

for i in range(1, 21):
    employees.append({
        "Employee_ID": f"EMP{i:03d}",
        "Employee_Name": f"Employee {i}",
        "Department": departments[(i - 1) % 5],
        "Basic_Salary": 2200 + (i * 150)
    })

# Load existing employee records
file_path = Path(__file__).parent / "Employee_Payroll_Data.csv"

if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        employees = list(csv.DictReader(file))

    for employee in employees:
       
        employee["Basic_Salary"] = float(employee["Basic_Salary"])
print("EMPLOYEE SALARY MANAGEMENT SYSTEM")
print("=" * 45)
print("Total Employees:", len(employees))

for employee in employees:
    print(employee)
    
    basic = employee["Basic_Salary"]
    employee["Allowance"] = round(basic * 0.10, 2)
    employee["Deduction"] = round(basic * 0.05, 2)
    employee["Gross_Salary"] = round(
        basic + employee["Allowance"], 2
    )
    employee["Net_Salary"] = round(
        employee["Gross_Salary"] - employee["Deduction"], 2
    )

print("\nPAYROLL SUMMARY")
print("=" * 45)

for employee in employees:
    print(employee["Employee_ID"],
          "Net Salary:", employee["Net_Salary"])
    
    
    # Export employee payroll dataset
file_path = Path(__file__).parent / "Employee_Payroll_Data.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=employees[0].keys())
    writer.writeheader()
    writer.writerows(employees)

print("\nCSV file saved successfully:")
print(file_path)


# Employee management functions
import math


def calculate_salary(employee):
    basic = employee["Basic_Salary"]
    employee["Allowance"] = round(basic * 0.10, 2)
    employee["Deduction"] = round(basic * 0.05, 2)
    employee["Gross_Salary"] = round(
        basic + employee["Allowance"], 2
    )
    employee["Net_Salary"] = round(
        employee["Gross_Salary"] - employee["Deduction"], 2
    )


def save_records():
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=employees[0].keys())
        writer.writeheader()
        writer.writerows(employees)


def get_salary():
    try:
        salary = float(input("Enter basic salary: "))
        if math.isfinite(salary) and salary > 0:
            return round(salary, 2)
    except ValueError:
        pass
    print("Invalid salary.")
    return None


while True:
    print("\nEMPLOYEE MANAGEMENT MENU")
    print("1. View all employees")
    print("2. Search employee by ID")
    print("3. View total payroll")
    print("4. View departmental payroll")
    print("5. Exit")
    print("6. Add new employee")
    print("7. Update employee salary")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        for employee in employees:
            print(employee)

    elif choice == "2":
        emp_id = input("Enter Employee ID: ").upper().strip()
        found = False
        for employee in employees:
            if employee["Employee_ID"] == emp_id:
                print(employee)
                found = True
                break
        if not found:
            print("Employee not found.")

    elif choice == "3":
        total = sum(e["Net_Salary"] for e in employees)
        print(f"Total Net Payroll: £{total:,.2f}")

    elif choice == "4":
        for department in departments:
            total = sum(
                e["Net_Salary"] for e in employees
                if e["Department"] == department
            )
            print(f"{department}: £{total:,.2f}")

    elif choice == "5":
        print("Thank you. System closed.")
        break

    elif choice == "6":
        emp_id = input("New Employee ID: ").upper().strip()

        if not emp_id or any(
            e["Employee_ID"] == emp_id for e in employees
        ):
            print("Invalid or duplicate Employee ID.")
            continue

        name = input("Employee name: ").strip()
        department = input("Department: ").strip()

        if not name or department not in departments:
            print("Invalid name or department.")
            print("Departments:", ", ".join(departments))
            continue

        salary = get_salary()
        if salary is None:
            continue

        employee = {
            "Employee_ID": emp_id,
            "Employee_Name": name,
            "Department": department,
            "Basic_Salary": salary
        }

        calculate_salary(employee)
        employees.append(employee)
        save_records()
        print("Employee added and saved successfully.")

    elif choice == "7":
        emp_id = input("Enter Employee ID: ").upper().strip()
        employee = next(
            (e for e in employees if e["Employee_ID"] == emp_id),
            None
        )

        if employee is None:
            print("Employee not found.")
            continue

        salary = get_salary()
        if salary is None:
            continue

        employee["Basic_Salary"] = salary
        calculate_salary(employee)
        save_records()
        print("Salary updated and saved successfully.")

    else:
        print("Invalid choice. Please try again.")