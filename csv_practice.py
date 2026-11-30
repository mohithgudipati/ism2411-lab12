#ISM2411 Lab 12. Read a Sales CSV and Write a Cleaned Report
#Mohith Gudipati

import csv
from datetime import datetime

SALES_PATH = "data/sales.csv"
CLEANED_PATH = "data/cleaned.csv"
LOG_PATH = "data/run_log.txt"

#Exercise 1: Get the file
print("=== Exercise 1: Get the file ===")
with open(SALES_PATH, "r") as f:
    print(f"Opened {SALES_PATH} successfully.")

#Exercise 2: Read and print rows 
print("\n=== Exercise 2: Raw rows ===")
with open(SALES_PATH, "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)  # every value is a string


#Exercise 3:Skip the header with next()
print("\n=== Exercise 3: Skip the header ===")
with open(SALES_PATH, "r") as f:
    reader = csv.reader(f)
    header = next(reader)
    print("Header:", header)
    for row in reader:
        print(row)

#Exercise 4:Compute totals
print("\n=== Exercise 4: Totals ===")
total_revenue = 0.0
with open(SALES_PATH, "r") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        product, price_str, qty_str = row
        price = float(price_str)
        qty = int(qty_str)
        total = price * qty
        total_revenue += total
        print(f"{product}: {qty} units × ${price:.2f} = ${total:.2f}")
print(f"Total revenue: ${total_revenue:,.2f}")