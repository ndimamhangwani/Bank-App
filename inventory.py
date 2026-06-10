# inventory.py
# TechBridle Foundation -- Module 5, Lesson 1 Homework
# The Inventory Tracker
 
# A list of dictionaries.
# Each dictionary represents one product with three pieces of information.
inventory = [
    {"name": "Laptop",      "price": 15000, "stock_count": 8},
    {"name": "Mouse",       "price":   350, "stock_count": 2},
    {"name": "Headphones",  "price":  1200, "stock_count": 4},
    {"name": "USB Hub",     "price":   450, "stock_count": 12},
    {"name": "Webcam",      "price":   800, "stock_count": 1},
]


# ADD THIS BELOW the inventory list
 
def check_reorder(items, threshold=5):
    """Returns a list of item names where stock is below the threshold.
    
    Args:
        items:     A list of product dictionaries.
                   Each dictionary must have "name" and "stock_count" keys.
        threshold: Items with stock below this number are flagged.
                   Default is 5 -- meaning stock of 4 or less triggers a flag.
    
    Returns:
        A list of strings -- the names of items that need reordering.
    """
    low_stock_items = []                          # start with an empty list
    for item in items:
        if item["stock_count"] < threshold:       # check each item's stock count
            low_stock_items.append(item["name"])  # add its name to the results list
    return low_stock_items                       # send the list back to the caller


def get_total_value(items):
    """Returns the total monetary value of all stock in the inventory.

    Total value = price * stock_count for every item, all added together.

    Args:
        items: A list of product dictionaries.
               Each must have "price" and "stock_count" keys.

    Returns:
        An integer -- the total rand value of all stock combined.
    """
    return sum(item["price"] * item["stock_count"] for item in items)
 
# ── Call the function ──────────────────────────────────────────────────────
# check_reorder returns a list of item names -- we store it in items_to_reorder
items_to_reorder = check_reorder(inventory)
 
# ── Print the formatted report ─────────────────────────────────────────────
# "=" * 40 repeats the "=" character 40 times -- creates a divider line
print("=" * 40)
print("    LOW STOCK ALERT REPORT")
print("=" * 40)
 
# Use an if/else to handle the case where nothing needs reordering
if len(items_to_reorder) == 0:
    print("All items are well stocked. No action required.")
else:
    # f-string: {len(items_to_reorder)} is replaced with the actual number
    print(f"Items requiring reorder ({len(items_to_reorder)} total):")
    for name in items_to_reorder:
        print(f"  --> {name}")
print("=" * 40)

# ── List Comprehension 1: all item names in UPPERCASE ─────────────────────
all_names_upper = [item["name"].upper() for item in inventory]

# ── List Comprehension 2: all prices sorted from lowest to highest ────────
all_prices_sorted = sorted([item["price"] for item in inventory])

# ── Print the results ──────────────────────────────────────────────────────
print("")
print("ALL PRODUCTS (uppercase):")
print(all_names_upper)

print("")
print("ALL PRICES (sorted lowest to highest):")
print(all_prices_sorted)

# ── Total stock value ──────────────────────────────────────────────────────
total_value = get_total_value(inventory)
print(f"\nTOTAL STOCK VALUE:  R{total_value:,}")
