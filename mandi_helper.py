import csv
from collections import defaultdict

FILENAME = "data.csv"

def analyze_sales(filename):
    total_revenue = 0.0
    total_qty = 0.0
    item_revenue = defaultdict(float)
    item_qty = defaultdict(float)
    item_count = defaultdict(int)
    rows = []

    with open(filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            item = row["item"].strip().lower()
            qty = float(row["qty_kg"])
            total = float(row["total_rs"])

            total_revenue += total
            total_qty += qty
            item_revenue[item] += total
            item_qty[item] += qty
            item_count[item] += 1
            rows.append(row)

    print("=" * 45)
    print("   MANDI STOCK HELPER - DAILY SALES REPORT")
    print("=" * 45)
    print(f"Total Entries Logged : {len(rows)}")
    print(f"Total Revenue        : Rs. {total_revenue:.2f}")
    print(f"Total Weight Logged  : {total_qty:.2f} kg (approx.)")
    print("-" * 45)

    # Top 5 by revenue
    print("Top 5 Items by Revenue:")
    sorted_rev = sorted(item_revenue.items(), key=lambda x: x[1], reverse=True)
    for idx, (item, rev) in enumerate(sorted_rev[:5], 1):
        print(f"  {idx}. {item.title():<15} -> Rs. {rev:.0f} ({item_qty[item]} kg/unit)")

    print("-" * 45)

    # Top 5 by quantity
    print("Top 5 Items by Quantity:")
    sorted_qty = sorted(item_qty.items(), key=lambda x: x[1], reverse=True)
    for idx, (item, qty) in enumerate(sorted_qty[:5], 1):
        print(f"  {idx}. {item.title():<15} -> {qty} kg/unit")

    print("-" * 45)

    # Special observations from notes
    print("Quick Notes / Flags (Sold Out or Unit-Based):")
    for row in rows:
        note = row["note"].lower()
        if any(word in note for word in ["khatam", "dabba", "gaddi", "sookha"]):
            print(f"  - [{row['timestamp']}] {row['item'].title()}: {row['note']}")

    print("=" * 45)

if __name__ == "__main__":
    analyze_sales(FILENAME)