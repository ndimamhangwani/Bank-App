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
    return low_stock_items   
