# Restaurant Menu & Order Management System

## Overview
This project is a simple Python-based Restaurant Management System built using basic data structures like lists and dictionaries. The aim of this assignment is to understand how real-world problems (like managing orders and inventory) can be solved using core Python concepts.

The program simulates a restaurant where we can view menu items, add/remove items from a cart, manage inventory, and analyze sales data.

## 1. Exploring the Menu
- Shows the entire menu arranged by categories (Desserts, Mains, and Starters).
- Displays the item's availability and price
- Computes:
  The menu's total items
  Available products
  The priciest item
  Items listed below 
## 2. Operations of Carts
- Put things in the cart
- Avoid including items that are unavailable or do not exist.
- If an item is already in the cart, update the quantity.
- Take items out of your cart.
- Create a final order summary using:
  "Subtotal"
  The 5% GST
  The entire amount owed
## 3. Inventory Control
- Creates an inventory backup using deep copy
- After an order is placed, stock is updated.
- Manages situations where there is not enough stock.
- When stock falls below the threshold, reorder alerts are displayed.
## 4. Sales Evaluation
- The daily total revenue is calculated.
- Finding the best-selling day
- Finding the most ordered item
- Dynamically adds new sales data