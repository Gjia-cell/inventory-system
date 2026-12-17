# Inventory Management System (Portfolio Project)

A small command-line inventory management application built to demonstrate
basic programming and software design skills for a Master of Information
Technology application.

## Overview

The application lets a user manage stock items: add, search, update, delete
products, review total stock value and flag low-stock items. All data is saved
to a local JSON file and reloaded on the next run, so the inventory persists
between sessions.

## Features

- Add a product (unique ID, name, category, quantity, unit price)
- List all products, sorted by ID
- Search by product ID, name or category
- Update product details (name, category, quantity, price)
- Delete a product
- Total stock value report
- Low-stock report against a chosen threshold
- Input validation: unique ID, non-negative quantity and price, non-empty name
- JSON file persistence with safe loading of a corrupted file

## Tech Stack

- Language: Python 3
- Standard library only: `json`, `os`, `typing` — no third-party dependencies
- Modular design: model, business logic and interface are separated
- Object-oriented design with a `Product` class and an `InventoryManager` class

## Project Structure

```
inventory-portfolio/
├── main.py        # Command-line interface / user interaction
├── inventory.py   # InventoryManager: CRUD, validation, reports, persistence
├── product.py     # Product data model and dictionary conversion
└── data/
    └── inventory.json   # Saved stock data (created automatically)
```

## How to Run

1. Install Python 3 (version 3.8 or above).
2. Open a terminal in this folder.
3. Run:

```bash
python3 main.py
```

Follow the on-screen menu. Data is stored in `data/inventory.json`.

## Skills Demonstrated

- Object-oriented programming: classes, encapsulation, instance methods
- CRUD operations and collection management
- Input validation and error handling (custom exception, safe parsing)
- File persistence: reading from and writing to JSON
- Separation of concerns: model, business logic and UI layers
- Clear, commented code and consistent naming

## Possible Extensions

- Import/export CSV reports
- Stock movement history (in/out transactions)
- A graphical user interface
- Database storage instead of a JSON file
- Unit tests for the inventory logic
