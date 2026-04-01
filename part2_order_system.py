#---Task 1 — Explore the Menu---
menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}
 
inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}
 
sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

#finding all the unique categories
categories = []
for item in menu.values():
    cat = item["category"]
    if cat not in categories:
        categories.append(cat)

#printing each category section
for cat in categories:
    print(f"====={cat}======")

#going through each item and checking its category
    for item_name, details in menu.items():
        if details["category"]== cat:

#checking the availabilty
          if details["available"]:
            status = ["Available"]
          else:
            status = ["Unavailable"]
        # printing them properly in structured manner
          print(f"{item_name:15}  ₹{details['price']:.2f}  {status}")

print("\n----- Menu Status ------")

#total numbver of items present
total_items = len(menu)
print("Total number of items on menu :", total_items)

#counting the available items
available_count = 0
for item in menu.values():
   if item["available"]:
      available_count +=1
print(" Total number of available items are:", available_count)

#finding the mostt expensive item on the menu
max_price = 0
max_item =""

for name, details in menu.items():
   if details["price"] > max_price:
      max_price = details["price"]
      max_item = name

print(" The Most expensive item:", max_item, "₹", max_price)

#for items under 150
print("\n All items priced  under ₹150:")
for name,details in menu.items():
   if details["price"]<150:
      print(name, "- ₹", details["price"])

# ---Task 2 — Cart Operations---

#lets start with any empty cart 
cart=[]

#writing a function to add an item 
def add_to_cart(item_name, quantity):
   #to check if item exists in menu
    if item_name not in menu:
       print(f"{item_name} not found in the menu")
       return
    #cgecking the availabilty
    if not menu[item_name]["available"]:
       print(f"{item_name} is currently unavailable")
       return
    #checking if it is already in the cart
    for item in cart:
       if item["item"] == item_name:
          #to icrease the quantity
          item["quantity"] += quantity
          print(f"updated{item_name} quantity to {item['quantity']}")
          return
       # if not in cart then add a new entry
    cart.append({
       "item":item_name,
       "quantity":quantity,
       "price":menu[item_name]["price"]

    })
    print(f"Added {item_name} x{quantity} to cart")
#funtion to remove an item 
def remove_from_cart(item_name):
   for item in cart:
      if item["item"] == item_name:
         cart.remove(item)
         print(f"{item_name} removed from the cart")
         return
      #if item not found
      print(f"{item_name} not found in cart")

# lwts write a function to update quantity
def update_quantity(item_name, quantity):
   for item in cart:
      if item["item"] == item_name:
         item["quantity"] =  quantity
      print(f"{item_name} quantity updated to {quantity}")
      return
   print(f"{item_name} not found in cart")

# printing cart for clarity after each step
def print_cart():
   print("\ncurrent cart:")
   if len(cart) == 0:
      print("cart is empty")
      return
   for item in cart:
      print(f"{item['item']} x{item['quantity']}  ₹{item['price']}")

#SIMULATION 

add_to_cart("Paneer Tikka", 2)
print_cart()
add_to_cart("Gulab Jamun", 1)
print_cart()
add_to_cart("Paneer Tikka", 1)
print_cart()
add_to_cart("Mystery Burger", 1)
print_cart
add_to_cart("Chicken Wings",1)
print_cart
remove_from_cart("Gulab Jamun")
print_cart

#Final order summary

print("\n====== Order Summary =======")
subtotal=0
for item in cart:
   total_price = item["quantity"] * item["price"]
   subtotal += total_price
   print(f"{item['item']:15} x{item['quantity']}  ₹{total_price:.2f}")
print("------------------------------")
gst=subtotal*0.05
total=subtotal+gst

print(f"Subtotal:   ₹{subtotal:.2f}")
print(f"GST (5%):   ₹{gst:.2f}")
print(f"Total Payable:    ₹{total:.2f}")
print("==========================")

#---Task 3 — Inventory Tracker with Deep Copy---

import copy
#taking backup before making any chnages
inventory_backup=copy.deepcopy(inventory)
print("\n---checking deep copy---")
#manually chainging one value to test
inventory["Paneer Tikka"]["stock"] = 5

print("Modified inventory stock:", inventory["Paneer Tikka"]["stock"])
print("Backup inventory stock:", inventory_backup["Paneer Tikka"]["stock"])

#restoring back to roginal

inventory = copy.deepcopy(inventory_backup)

print("\n Inventory restored\n")

#order fulfilment

print("---Pocessing the order---")

for item in cart:
   item_name = item["item"]
   quantity_needed = item["quantity"]

#checking if item exists in inventory 
if item_name in inventory:
   available_stock = inventory[item_name]["stock"]
   # if enough stock is there
   if available_stock>= quantity_needed:
      inventory[item_name]["stock"] -= quantity_needed
   else:
      print(f"warning: only {available_stock} {item_name} available, reducing accordingly")
      inventory[item_name]["stock"] = 0 

      #REORDER ALERT CHECK
print("\n---Reorder Alert---")
for item_name,details in inventory.items():
   stock = details["stock"]
   reorder_level = details["reorder_level"]

   if stock <= reorder_level:
      print(f" ⚠ Reorder Alert: {item_name} - only {stock} unit(s) left (reorder level: {reorder_level})")     
      
      #Final check for deep copy
print("\n--- Final Inventory ---")
for item, details in inventory.items():
   print(item, ":",details)
print("\n ---- Backup Inventory ----")
for item, details in inventory_backup.items():
    print(item,":",  details)

#---Task 4 — Daily Sales Log Analysis ---

print("\n--- Revenue Per Day---")

revenue={}
#calculating revenue per day
for date in sales_log:
   total=0
   for order in sales_log[date]:
      total+= order["total"]
   revenue[date] = total
   print(date, "₹", total)
#best selling day
best_day = max(revenue, key=revenue.get)
print("\nBest Selling Day:", "₹", revenue[best_day])
#most ordered item
item_count = {}
for orders in sales_log.values():
   for order in orders:
      for item in order["items"]:
         item_count[item] = item_count.get(item,0) +1
most_item = max(item_count, key=item_count.get)
print("\nMost Ordered Item:", most_item)   

#adding new day
sales_log["2025-01-05"] = [
   {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]

print("\n----updated revenue---")
revenue={}
for date in sales_log:
   total=0
   for order in sales_log[date]:
      total +=order["total"]
   revenue[date] = [total]
   print(date, "₹", total)
best_day = max(revenue,key=revenue.get)
print("\n updated best day:", best_day)

#enumerate others

print("\n--- All Ordera---")

all_orders = []
for date in sales_log:
   for order in sales_log[date]:
      all_orders.append((date, order))
for i,(date,order) in enumerate(all_orders,1):
   items=", ".join(order["items"])
   print(f"{i}. [{date}] order #{order['order_id']} - ₹{order['total']} -{items}")