# Pizza Restaurant Management System (Python Console Application)

---

# Project Description

The Pizza Restaurant Management System is a console-based application designed to streamline operations for both customers and employees. Built using Python and powered by a local SQLite database (`pizza.db`), the system handles user registration, secure authentication, dynamic food ordering, dining table tracking, inventory/menu management, and daily financial reporting.

---

# Features

## 1. Dual-Role Homepage
- Categorizes users into **Employees** or **Customers** upon entry.
- Routes users to respective registration, login, or dashboard flows.

---

## 2. Customer Portal
- **Sign Up & Login:** Creates and validates unique customer profiles securely within the database.
- **Profile Management:** Customers can view their personal data or dynamically update specific details (Name, Phone, Postcode, Address, Password).
- **Dining Table Selection:** Fetches live data from the database to display only "Available" tables (1–10) and automatically switches their status to "Occupied" upon selection.
- **Interactive Ordering:** Allows customers to browse the live food menu, add multiple items sequentially, and auto-calculates order totals.
- **Receipt & History Tracking:** Generates a randomized Order ID (1000–1999) and issues an itemized receipt displaying total quantities and prices in RM. Customers can also lookup past order details at any time using their Order ID.

---

## 3. Employee Dashboard
- **Authentication:** Secure workspace login for registered restaurant staff.
- **Staff Profiles:** View and update individual employee profile details.
- **Menu Management (CRUD):** Fully control the restaurant offerings by viewing the menu, inserting new food items, updating descriptions/prices, or deleting items entirely.
- **Table Management:** Manually oversee and update the availability status of all 10 dining tables.
- **Customer CRM Insights:** Sort and display the entire customer base alphabetically by **Username** or geographically by **Postcode**.
- **Order Overrides:** Ability to cancel and delete active or past customer orders from the system using an Order ID.
- **Daily Sales Report:** Aggregates and returns total revenue calculated for any specific operational date (`mm/dd/yy`).

---

# Programming Concepts Used

This project demonstrates proficiency in fundamental software development and database design concepts:

- ✔ **Relational Database Integration:** Comprehensive use of `sqlite3` for persistent data storage across multiple tables (`customer`, `employee`, `menu`, `tables`, `orders`) handling full CRUD operations.
- ✔ **Modular Programming:** Structured clean, reusable code completely driven by functional design.
- ✔ **Data Validation & Flow Control:** Implements loop mechanisms (`while True`) and conditional logic (`if-elif-else`) to gracefully catch bad inputs and handle user traffic.
- ✔ **Standard Library Integration:** Leverages Python’s built-in `datetime` library for dynamic timestamps and `random` for unique identifier generation.

---

# Default Menu Configuration

The system initializes with a foundational menu tracking pricing in Malaysian Ringgit (RM):

| Pizza Item | Base Price |
| :--- | :--- |
| Triple Chicken | RM10 |
| Island Supreme | RM10 |
| Chicken Supreme | RM10 |
| Hawaii Supreme | RM10 |

---

# Program Validation

To maintain data integrity, the system includes native error boundaries for:
- Invalid menu role selections.
- Duplicate data re-entries during sign-up routines.
- Checking for invalid or mismatched login credentials.
- Guardrails against choosing non-existent dining tables or out-of-bounds Order IDs.
- Catching unlisted menu requests during the food ordering loop.
