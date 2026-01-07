# Global Supply Chain Data Engineering (Python)

## 📌 Project Overview

This project demonstrates how to work with **deeply nested supply chain data**
using **pure Python**, without external libraries.

It focuses on building strong foundations in:
- Data cleaning
- Structural cleanup
- Data uncoupling (flattening)
- Aggregation and analytics

The project is designed as a **final mastery project** before transitioning
into **Pandas and Data Science workflows**.


## 🧠 Concepts Demonstrated

This project covers:

- Deep nested dictionary traversal
- Safe deletion patterns (collect → delete)
- Structural cleanup (inside → outside)
- Data uncoupling into flat row-based structures
- Grouping and aggregation logic
- Computing totals and averages
- Thinking in rows and metrics (pre-Pandas mindset)

## 🌍 Dataset Description

The dataset models a **global supply chain system** with the following hierarchy:

- Regions
  - Countries
    - Warehouses
      - Sections
        - Items (name, quantity, price)

The dataset intentionally includes invalid data such as:
- Missing names
- Invalid quantities
- Missing prices

This simulates **real-world messy enterprise data**.


## ⚙️ Project Workflow

The script follows these steps:

### 1️⃣ Deep Traversal
Traverses and prints all nested items with full context.

### 2️⃣ Data Cleaning
Removes items with:
- Missing names
- Invalid quantities
- Missing or invalid prices

### 3️⃣ Structural Cleanup
Deletes empty:
- Sections
- Warehouses
- Countries
- Regions

### 4️⃣ Data Uncoupling (Flattening)
Converts nested item records into flat rows suitable for analysis.

### 5️⃣ Aggregation
Computes:
- Total inventory value per section
- Average item price per country

All operations are performed using **pure Python**.


## 📂 Project Structure
global-supply-chain-data-engineering/
│
├── global_supply_chain_data_engineering.py
└── README.md

## ▶️ How to Run

1. Clone or download the repository
2. Ensure Python 3 is installed
3. Run:

```bash
python global_supply_chain_data_engineering.py

✍️ Author

Udeme Ebere

Learning Python, SQL, Data Science, and Machine Learning
step-by-step from first principles with strong emphasis on correctness and clarity.



