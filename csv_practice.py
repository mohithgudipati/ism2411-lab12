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