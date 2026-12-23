
# Task 02 – Simulate Firmware

## Project Overview

This project implements a Python-based firmware simulator for a fictional sensor monitoring system. It reads simulated sensor records, validates input data, compares sensor readings against thresholds, and generates firmware states.

This is a software simulation using synthetic practice data. No physical hardware or real-time sensors are used.

## Tools and Technologies

- Python 3.14.11
- Microsoft Excel
- CSV files
- Python standard libraries: csv and pathlib

## Project Structure

```text
Task_02_Simulate_Firmware/
├── Input/
│   └── practice-data.csv
├── Output/
│   └── firmware_output.csv
├── Evidence/
│   ├── validation_results.csv
│   ├── Firmware_Simulation_Output.png
│   └── Excel_Output.png
├── Source_Code/
│   └── firmware_simulator.py
└── README.md
```

## Implementation

The simulator:

1. Reads practice-data.csv.
2. Checks required fields.
3. Validates sensor types and numeric values.
4. Compares readings with thresholds.
5. Assigns firmware states.
6. Saves processed records to firmware_output.csv.

## Firmware State Logic

| Condition | Firmware State |
|---|---|
| Value ≤ threshold | NORMAL |
| Value > threshold | ALERT |
| Missing or invalid input | INVALID |

The original status field is preserved. Two additional fields, firmware_state and validation_message, are added.

## Validation Results

| Test ID | Test Case | Expected | Observed | Result |
|---|---|---|---|---|
| T01 | Normal input | NORMAL | NORMAL | PASS |
| T02 | Missing input | INVALID | INVALID | PASS |
| T03 | Unsupported sensor type | INVALID | INVALID | PASS |

All three tests were executed, and the observed results matched the expected results.

## Assumptions

- The supplied practice-data.csv is the primary input.
- Supported sensor types are voltage, current and temperature.
- A reading equal to its threshold is NORMAL.
- Missing required fields and non-numeric readings are INVALID.

## Limitations

- Software simulation only.
- No physical sensors or microcontrollers.
- No real-time sensor sampling.
- Measurement units are not specified in the supplied data dictionary.

## Conclusion

The simulator processed 24 practice records and generated a separate output CSV file. Three validation cases were executed with matching expected and observed results.
