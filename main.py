import csv
import os
from appliance import Appliance, TV, Fan

CSV_FILE = "appliances.csv"
ELECTRICITY_RATE = 0.25  # Cost per kWh in currency units


# Load saved appliances from appliances.csv on startup
def load_appliances():
    appliances = []
    if not os.path.exists(CSV_FILE):
        return appliances

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            app_type = row["type"].strip()
            brand = row["brand"].strip()
            power = float(row["power"])
            hours = float(row["hours_used"])

            if app_type in ("TV", "Television"):
                appliances.append(TV(brand, power, hours))
            elif app_type == "Fan":
                appliances.append(Fan(brand, power, hours))
            else:
                appliances.append(Appliance(brand, power, hours))
    return appliances


# Save all appliances back to appliances.csv
def save_appliances(appliances):
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["type", "brand", "power", "hours_used"])
        for item in appliances:
            writer.writerow([
                item.get_appliance_type(),
                item.get_brand(),
                item.get_power(),
                item.get_hours_used()
            ])


# Calculate daily electricity cost from kWh and rate
def calculate_cost(kwh, rate=ELECTRICITY_RATE):
    return round(kwh * rate, 2)


# Safely read a number from user input without crashing
def get_valid_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


# Add a new appliance object to the list
def add_appliance(appliances):
    print("\n--- Add New Appliance ---")
    print("1. General Appliance")
    print("2. Television (TV)")
    print("3. Fan")
    choice = input("Choose appliance type (1-3): ").strip()

    brand = input("Enter brand name: ").strip()
    if not brand:
        print("Brand name cannot be empty.")
        return

    power = get_valid_float("Enter power rating in Watts (e.g., 150): ")
    hours = get_valid_float("Enter daily hours used (0-24): ")

    try:
        if choice == "2":
            new_item = TV(brand, power, hours)
        elif choice == "3":
            new_item = Fan(brand, power, hours)
        else:
            new_item = Appliance(brand, power, hours)

        appliances.append(new_item)
        save_appliances(appliances)
        print(f"Added {new_item.get_brand()} ({new_item.get_appliance_type()}) successfully!")
    except ValueError as error:
        print(f"Error: {error}")


# Display all stored appliances with daily kWh and cost
def view_appliances(appliances):
    print("\n--- Household Appliances ---")
    if not appliances:
        print("No appliances recorded yet.")
        return

    total_kwh = 0
    total_cost = 0

    for index, item in enumerate(appliances, start=1):
        kwh = item.calculate_usage()
        cost = calculate_cost(kwh)
        total_kwh += kwh
        total_cost += cost
        print(
            f"{index}. [{item.get_appliance_type()}] {item.get_brand()} | "
            f"{item.get_power()}W | {item.get_hours_used()} hrs/day | "
            f"Usage: {kwh:.2f} kWh | Cost: ${cost:.2f}"
        )

    print("-" * 60)
    print(f"Total Daily Usage: {total_kwh:.2f} kWh | Total Daily Cost: ${total_cost:.2f}")


# Main menu loop
def main():
    appliances = load_appliances()

    while True:
        print("\n=== Home Energy Monitor Menu ===")
        print("1. Add Appliance")
        print("2. View All Appliances & Energy Cost")
        print("3. Exit")

        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            add_appliance(appliances)
        elif choice == "2":
            view_appliances(appliances)
        elif choice == "3":
            print("Exiting Home Energy Monitor.")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()