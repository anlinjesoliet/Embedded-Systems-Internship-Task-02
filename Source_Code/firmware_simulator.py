
import csv
from pathlib import Path

# Project folder locations
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "Input" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "Output" / "firmware_output.csv"

# Supported sensor types in the supplied practice dataset
VALID_SENSORS = {"voltage", "current", "temperature"}


# Function to check one sensor record
def process_record(record):

    required_fields = [
        "sample_id", "timestamp", "sensor",
        "value", "threshold", "status"
    ]

    # Check for missing fields
    for field in required_fields:
        if field not in record or str(record[field]).strip() == "":
            return "INVALID", "Missing or empty field: " + field

    # Check sensor type
    sensor = record["sensor"].strip().lower()

    if sensor not in VALID_SENSORS:
        return "INVALID", "Unsupported sensor type"

    # Check numeric values
    try:
        value = float(record["value"])
        threshold = float(record["threshold"])
    except ValueError:
        return "INVALID", "Value or threshold is not numeric"

    # Check threshold logic
    if value > threshold:
        return "ALERT", "Value exceeded threshold"
    else:
        return "NORMAL", "Value within threshold"


# Read input and process sensor records
def run_simulator():

    if not INPUT_FILE.exists():
        print("Error: Input file not found.")
        return

    output_records = []

    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            print("Error: Input file is empty or has no header.")
            return

        for record in reader:
            state, message = process_record(record)

            record["firmware_state"] = state
            record["validation_message"] = message

            output_records.append(record)

    # Save processed records
    if output_records:
        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        fieldnames = list(output_records[0].keys())

        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(output_records)

    print("Firmware simulation completed.")
    print("Total records:", len(output_records))
    print("Output saved to:", OUTPUT_FILE)


# Run validation tests
def run_validation_tests():

    print("\nVALIDATION TEST RESULTS")

    # T01: Normal input
    normal_record = {
        "sample_id": "TEST-001",
        "timestamp": "2026-01-01T08:00:00Z",
        "sensor": "voltage",
        "value": "42",
        "threshold": "60",
        "status": "open"
    }

    # T02: Missing value
    missing_record = {
        "sample_id": "TEST-002",
        "timestamp": "2026-01-01T08:05:00Z",
        "sensor": "voltage",
        "value": "",
        "threshold": "60",
        "status": "open"
    }

    # T03: Unsupported sensor type
    invalid_record = {
        "sample_id": "TEST-003",
        "timestamp": "2026-01-01T08:10:00Z",
        "sensor": "pressure",
        "value": "45",
        "threshold": "60",
        "status": "open"
    }

    tests = [
        ("T01 - Normal input", normal_record, "NORMAL"),
        ("T02 - Missing input", missing_record, "INVALID"),
        ("T03 - Constraint violation", invalid_record, "INVALID")
    ]

    for test_name, record, expected in tests:
        observed, message = process_record(record)

        if observed == expected:
            result = "PASS"
        else:
            result = "FAIL"

        print(test_name)
        print("Expected:", expected)
        print("Observed:", observed)
        print("Result:", result)
        print("Details:", message)
        print("------------------------")


# Main program
if __name__ == "__main__":
    run_simulator()
    run_validation_tests()
