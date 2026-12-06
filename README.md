

My project's goal is to help households monitor or track their electricity usage for a better understanding of their energy consumption.

# Home Energy Monitor (UFP0007)

**Student ID:** MO1150060  
**Module:** UFP0007 – Object-Oriented Programming  
**Project Option:** Option C – Home Energy Monitor  

## Overview
The **Home Energy Monitor** is an object-oriented Python application that allows users to record household appliances, calculate daily electricity consumption in kilowatt-hours (kWh), estimate daily electricity costs, and persist appliance data across sessions using a CSV file (`appliances.csv`).

## Project Structure
* `appliance.py` – Defines the base `Appliance` class and specialized subclasses (`TV` and `Fan`) with encapsulation, polymorphism, and `ValueError` input validation.
* `main.py` – Provides the interactive command-line menu, input validation helpers, cost calculation, and CSV read/write persistence.
* `appliances.csv` – Stores saved appliance records (`type`, `brand`, `power`, `hours_used`).
* `Class diagram.png` – UML class diagram illustrating inheritance and methods across `Appliance`, `TV`, and `Fan`.
* - `TESTPLAN.md` – Contains the 10-case test plan with inputs, expected results, actual results, and pass/fail status.

## Features
* **Object-Oriented Design:** Uses inheritance and polymorphism to model general appliances alongside specific appliance types (`TV` and `Fan`).
* **Energy & Cost Calculation:** Automatically converts power ratings (Watts) and daily usage hours into kWh (`(power * hours) / 1000`) and calculates estimated daily cost.
* **Persistent Storage:** Loads existing appliances from `appliances.csv` on startup and saves newly added appliances immediately.
* **Robust Error Handling:** Validates numeric inputs and rejects invalid values (such as negative power ratings or usage hours outside `0–24`) without crashing.

## How to Run
1. Ensure **Python 3.8+** is installed.
2. Clone or download this repository and open the folder in PyCharm (or a terminal).
3. Run the main program:
   ```bash
   python main.py
   