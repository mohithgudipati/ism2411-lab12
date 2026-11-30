#ISM2411 Lab 12. Read a Sales CSV and Write a Cleaned Report
#Mohith Gudipati

#Reflection:
#1. Lab 12 has taught me that python is able to read a file, calculate total value, filter each row, and be able to make a new file in the same cohesive script. I can run the same script on a different file very fast so it is not like Excel where I need to repeat the same steps. I think Excel is better for charts and small datasets but Python is supreme in big files and repetitive tasks.
#2. A good example of a business using this would be a sales log that is tracked daily. This log will add a new lie of code each day with the date of that day and the total sales of that day. Append is the right tool because it saves your old lines of code and adds all your new lines to the end of your file.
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


#Exercise 5: Filter (total > $100) and write data/cleaned.csv
print("\n=== Exercise 5: Filter and write ===")
all_rows = 0
high_value = []
with open(SALES_PATH, "r") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        all_rows += 1
        product, price_str, qty_str = row
        price = float(price_str)
        qty = int(qty_str)
        total = price * qty
        if total > 100:
            high_value.append([product, price, qty, f"{total:.2f}"])

with open(CLEANED_PATH, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Product", "Price", "Qty", "Total"])
    writer.writerows(high_value)

print(f"Wrote {len(high_value)} rows to {CLEANED_PATH} (original had {all_rows} rows)")

#Exercise 6: csv.DictReader
# Comparison: the csv.reader gives us each row as a list, which makes it very easy when our file is small and the column are not shifting.
# csv.DictReader lets us acess the indivudal columns by their given name like for example row["price"]. This makes it so it easier to read even when the columns are shifting around.

print("\n=== Exercise 6: DictReader ===")
dict_total = 0.0
with open(SALES_PATH, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        product = row["product"]
        price = float(row["price"])
        qty = int(row["quantity"])
        total = price * qty
        dict_total += total
        print(f"{product}: {qty} units × ${price:.2f} = ${total:.2f}")
print(f"Total revenue (DictReader): ${dict_total:,.2f}")
print("Matches Exercise 4:", round(dict_total, 2) == round(total_revenue, 2))


#Exercise 7: Sales summary by product
print("\n=== Exercise 7: Summary by product ===")
summary = {}
with open(SALES_PATH, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        revenue = float(row["price"]) * int(row["quantity"])
        summary[row["product"]] = summary.get(row["product"], 0) + revenue

for product in sorted(summary):
    print(f"{product}: ${summary[product]:,.2f}")

#Exercise 8: Append mode log
print("\n=== Exercise 8: Run log ===")
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open(LOG_PATH, "a") as f:
    f.write(f"{timestamp} - total revenue: ${total_revenue:,.2f}\n")
print(f"Appended a line to {LOG_PATH}")