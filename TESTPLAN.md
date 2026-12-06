# Test Plan – Home Energy Monitor (Option C)

**Student ID:** M01150060  
**Module:** UFP0007 – Fundamentals of Computing and Software Development  

| No. | Test | Data | Input | Expected | Actual | Pass/Fail |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | First run with no CSV file | Boundary | Delete `appliances.csv`, run `main.py`, choose `2` | Prints `No appliances recorded yet.` without crashing | Prints `No appliances recorded yet.` | Pass |
| 2 | Add a valid TV | Normal | `1`, `2` (TV), `Samsung`, `100`, `5` | Added and saved to `appliances.csv` (`0.50 kWh`) | Added and saved to `appliances.csv` | Pass |
| 3 | Add a valid Fan | Normal | `1`, `3` (Fan), `Panasonic`, `60`, `8` | Added and saved to `appliances.csv` (`0.48 kWh`) | Added and saved to `appliances.csv` | Pass |
| 4 | Add a General Appliance | Normal | `1`, `1`, `Fridge`, `200`, `24` | Added and saved to `appliances.csv` (`4.80 kWh`) | Added and saved to `appliances.csv` | Pass |
| 5 | View appliances and cost | Normal | `2` | Shows all items with daily kWh and total cost | Exact usage and cost displayed | Pass |
| 6 | Save and reload on restart | Normal | `3` (Exit), run `main.py`, choose `2` | Reloads all saved appliances from `appliances.csv` | Reloaded all saved appliances | Pass |
| 7 | Hours out of range (`> 24`) | Invalid | `1`, `2`, `LG`, `120`, `25` | Prints `Error: Hours used must be between 0 and 24.` | Error message printed cleanly | Pass |
| 8 | Negative power rating | Invalid | `1`, `3`, `Dyson`, `-50`, `4` | Prints `Error: Power (W) must be greater than 0.` | Error message printed cleanly | Pass |
| 9 | Non-numeric power input | Invalid | `1`, `1`, `Heater`, `abc` then `1000`, `2` | Prints `Invalid input. Please enter a valid number.` and asks again | Asks again without crashing | Pass |
| 10 | Invalid menu option | Invalid | `9` | Prints `Invalid option. Please choose 1, 2, or 3.` | Warning printed cleanly | Pass |
