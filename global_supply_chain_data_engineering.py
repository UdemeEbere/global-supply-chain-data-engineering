"""
Project: Global Supply Chain Data Engineering (Nested Structures)
Author: Udeme Ebere

This project demonstrates deep nested dictionary traversal, data cleaning,
structural cleanup, data uncoupling (flattening), and aggregation using pure Python.
It is designed as a strong foundation before transitioning to Pandas.
"""

# -----------------------------
# DATASET
# -----------------------------
system = {
    "regions": {
        "WestAfrica": {
            "countries": {
                "Nigeria": {
                    "warehouses": {
                        "LagosWH": {
                            "sections": {
                                "Electronics": {
                                    "items": {
                                        101: {"name": "Laptop", "quantity": 50, "price": 1200},
                                        102: {"name": None, "quantity": 20, "price": 800},
                                        103: {"name": "Tablet", "quantity": -5, "price": 400},
                                    }
                                },
                                "Furniture": {
                                    "items": {
                                        201: {"name": "Chair", "quantity": 100, "price": 50},
                                        202: {"name": "Desk", "quantity": 0, "price": 150},
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        "Europe": {
            "countries": {
                "Germany": {
                    "warehouses": {
                        "BerlinWH": {
                            "sections": {
                                "Electronics": {
                                    "items": {
                                        101: {"name": "Laptop", "quantity": 30, "price": 1300},
                                        301: {"name": "Phone", "quantity": 70, "price": None},
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

# -----------------------------
# TASK 1 — DEEP PRINTING
# -----------------------------
print("\n--- ALL ITEMS (RAW DATA) ---")

regions = system["regions"]

for region, region_data in regions.items():
    for country, country_data in region_data["countries"].items():
        for warehouse, warehouse_data in country_data["warehouses"].items():
            for section, section_data in warehouse_data["sections"].items():
                for item_id, info in section_data["items"].items():
                    print(
                        f"{region} | {country} | {warehouse} | {section} | "
                        f"{item_id} | {info['name']} | {info['quantity']} | {info['price']}"
                    )

# -----------------------------
# TASK 2 — DATA CLEANING
# -----------------------------
for region_data in regions.values():
    for country_data in region_data["countries"].values():
        for warehouse_data in country_data["warehouses"].values():
            for section_data in warehouse_data["sections"].values():

                items_to_delete = set()

                for item_id, info in section_data["items"].items():
                    if info["name"] is None:
                        items_to_delete.add(item_id)
                        continue
                    if info["quantity"] <= 0:
                        items_to_delete.add(item_id)
                        continue
                    if info["price"] is None or info["price"] <= 0:
                        items_to_delete.add(item_id)

                for item_id in items_to_delete:
                    del section_data["items"][item_id]

# -----------------------------
# TASK 3 — STRUCTURAL CLEANUP
# -----------------------------

# Remove empty sections
for region_data in regions.values():
    for country_data in region_data["countries"].values():
        for warehouse_data in country_data["warehouses"].values():

            sections_to_delete = set()

            for section, section_data in warehouse_data["sections"].items():
                if not section_data["items"]:
                    sections_to_delete.add(section)

            for section in sections_to_delete:
                del warehouse_data["sections"][section]

# Remove empty warehouses
for region_data in regions.values():
    for country_data in region_data["countries"].values():

        warehouses_to_delete = set()

        for warehouse, warehouse_data in country_data["warehouses"].items():
            if not warehouse_data["sections"]:
                warehouses_to_delete.add(warehouse)

        for warehouse in warehouses_to_delete:
            del country_data["warehouses"][warehouse]

# Remove empty countries
for region_data in regions.values():

    countries_to_delete = set()

    for country, country_data in region_data["countries"].items():
        if not country_data["warehouses"]:
            countries_to_delete.add(country)

    for country in countries_to_delete:
        del region_data["countries"][country]

# Remove empty regions
regions_to_delete = set()

for region, region_data in regions.items():
    if not region_data["countries"]:
        regions_to_delete.add(region)

for region in regions_to_delete:
    del regions[region]

# -----------------------------
# TASK 4 — DATA UNCOUPLING (FLATTENING)
# -----------------------------
rows = []

for region, region_data in regions.items():
    for country, country_data in region_data["countries"].items():
        for warehouse, warehouse_data in country_data["warehouses"].items():
            for section, section_data in warehouse_data["sections"].items():
                for item_id, info in section_data["items"].items():
                    rows.append(
                        (
                            region,
                            country,
                            warehouse,
                            section,
                            item_id,
                            info["name"],
                            info["quantity"],
                            info["price"]
                        )
                    )

print("\n--- FLATTENED ROWS ---")
for row in rows:
    print(row)

# -----------------------------
# TASK 5A — TOTAL INVENTORY VALUE PER SECTION
# -----------------------------
value_by_section = {}

for row in rows:
    section = row[3]
    quantity = row[6]
    price = row[7]
    value = quantity * price

    if section not in value_by_section:
        value_by_section[section] = []

    value_by_section[section].append(value)

total_value_by_section = {
    section: sum(values)
    for section, values in value_by_section.items()
}

print("\n--- TOTAL INVENTORY VALUE PER SECTION ---")
print(total_value_by_section)

# -----------------------------
# TASK 5B — AVERAGE PRICE PER COUNTRY
# -----------------------------
price_by_country = {}

for row in rows:
    country = row[1]
    price = row[7]

    if country not in price_by_country:
        price_by_country[country] = []

    price_by_country[country].append(price)

average_price_by_country = {
    country: sum(prices) / len(prices)
    for country, prices in price_by_country.items()
}

print("\n--- AVERAGE PRICE PER COUNTRY ---")
print(average_price_by_country)
