"""
Part B – Pandas Fundamentals (30 Marks)
Demonstrates Series, DataFrames, filtering, groupby, and merging.
"""

import pandas as pd
import numpy as np


def section(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print('=' * 60)


# ---------------------------------------------------------------------------
# 1. Data Structures – Series and DataFrames
# ---------------------------------------------------------------------------
def data_structures():
    section("1. Series and DataFrames")

    # Pandas Series
    temperatures = pd.Series(
        [22.5, 24.0, 19.8, 21.3, 25.1],
        index=["Mon", "Tue", "Wed", "Thu", "Fri"],
        name="temperature_c"
    )
    print("Series (temperatures):")
    print(temperatures)
    print(f"\nMean temperature: {temperatures.mean():.1f}°C")

    # Pandas DataFrame
    students = pd.DataFrame({
        "name": ["Ali", "Sara", "Omar", "Fatima", "Hassan"],
        "age": [20, 21, 19, 22, 20],
        "department": ["CS", "EE", "CS", "ME", "EE"],
        "gpa": [3.5, 3.8, 3.2, 3.9, 3.6]
    })
    print("\nDataFrame (students):")
    print(students)
    print("\nData types:")
    print(students.dtypes)
    print("\nShape:", students.shape)


# ---------------------------------------------------------------------------
# 2. Basic Operations – Indexing, Filtering, Sorting, Selection
# ---------------------------------------------------------------------------
def basic_operations():
    section("2. Indexing, Filtering, Sorting & Selection")

    df = pd.DataFrame({
        "product": ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard"],
        "category": ["Electronics", "Electronics", "Electronics", "Electronics", "Accessories"],
        "price": [1200, 800, 450, 350, 75],
        "stock": [15, 50, 30, 20, 100],
        "rating": [4.5, 4.8, 4.2, 4.6, 4.0]
    })

    print("Original DataFrame:")
    print(df)

    # Indexing – select column
    print("\n--- Column selection ---")
    print(df["product"])

    # Filtering – rows where price > 400
    print("\n--- Filter: price > 400 ---")
    expensive = df[df["price"] > 400]
    print(expensive)

    # Multiple conditions
    print("\n--- Filter: Electronics AND rating >= 4.5 ---")
    filtered = df[(df["category"] == "Electronics") & (df["rating"] >= 4.5)]
    print(filtered)

    # Sorting
    print("\n--- Sorted by price (descending) ---")
    sorted_df = df.sort_values("price", ascending=False)
    print(sorted_df)

    # Selection with loc and iloc
    print("\n--- loc: rows 0-2, columns product & price ---")
    print(df.loc[0:2, ["product", "price"]])

    print("\n--- iloc: first 3 rows, first 3 columns ---")
    print(df.iloc[0:3, 0:3])


# ---------------------------------------------------------------------------
# 3. Aggregation – groupby
# ---------------------------------------------------------------------------
def aggregation():
    section("3. GroupBy Aggregation")

    sales = pd.DataFrame({
        "region": ["North", "South", "North", "South", "East", "East", "North"],
        "product": ["A", "A", "B", "B", "A", "B", "A"],
        "units_sold": [120, 95, 80, 110, 60, 75, 130],
        "revenue": [12000, 9500, 8000, 11000, 6000, 7500, 13000]
    })

    print("Sales DataFrame:")
    print(sales)

    # Group by region – sum and mean
    print("\n--- Total revenue by region ---")
    region_revenue = sales.groupby("region")["revenue"].sum()
    print(region_revenue)

    print("\n--- Average units sold by region ---")
    region_avg = sales.groupby("region")["units_sold"].mean()
    print(region_avg)

    # Multiple aggregations
    print("\n--- Multiple aggregations by region ---")
    summary = sales.groupby("region").agg({
        "units_sold": ["sum", "mean"],
        "revenue": ["sum", "max"]
    })
    print(summary)

    # Group by multiple columns
    print("\n--- Group by region AND product ---")
    multi_group = sales.groupby(["region", "product"])["revenue"].sum()
    print(multi_group)


# ---------------------------------------------------------------------------
# 4. Merging and Joining DataFrames
# ---------------------------------------------------------------------------
def merging():
    section("4. Merging and Joining DataFrames")

    employees = pd.DataFrame({
        "emp_id": [1, 2, 3, 4],
        "name": ["Alice", "Bob", "Charlie", "Diana"],
        "dept_id": [10, 20, 10, 30]
    })

    departments = pd.DataFrame({
        "dept_id": [10, 20, 30, 40],
        "dept_name": ["Engineering", "Marketing", "HR", "Finance"]
    })

    salaries = pd.DataFrame({
        "emp_id": [1, 2, 3, 5],
        "salary": [75000, 68000, 82000, 90000]
    })

    print("Employees:")
    print(employees)
    print("\nDepartments:")
    print(departments)
    print("\nSalaries:")
    print(salaries)

    # Inner merge – employees with their department names
    inner_merge = pd.merge(employees, departments, on="dept_id", how="inner")
    print("\n--- Inner merge (employees + departments) ---")
    print(inner_merge)
    print("Result: Only employees with matching dept_id are kept.")

    # Left merge – all employees, with salary if available
    left_merge = pd.merge(employees, salaries, on="emp_id", how="left")
    print("\n--- Left merge (employees + salaries) ---")
    print(left_merge)
    print("Result: All employees kept; missing salary shown as NaN (Diana).")

    # Outer merge – all records from both tables
    outer_merge = pd.merge(employees, salaries, on="emp_id", how="outer")
    print("\n--- Outer merge (employees + salaries) ---")
    print(outer_merge)
    print("Result: All emp_ids from both tables; emp_id 5 has no name.")

    # Concatenation (stacking DataFrames vertically)
    new_hires = pd.DataFrame({
        "emp_id": [5, 6],
        "name": ["Eve", "Frank"],
        "dept_id": [20, 10]
    })
    combined = pd.concat([employees, new_hires], ignore_index=True)
    print("\n--- Concatenation (employees + new hires) ---")
    print(combined)


def main():
    print("PKCERT Task 04 – Part B: Pandas Fundamentals")
    data_structures()
    basic_operations()
    aggregation()
    merging()
    print("\n" + "=" * 60)
    print("  Part B completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
