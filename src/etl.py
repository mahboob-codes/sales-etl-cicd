
import csv
from pathlib import Path

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Define source and destination paths
INPUT_FILE = BASE_DIR / "data" / "sales.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_FILE = OUTPUT_DIR / "sales_transformed.csv"


def extract_data():
    """Read sales data from CSV."""

    with open(INPUT_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def transform_data(records):
    """Calculate total amount for each order."""

    transformed_records = []

    for record in records:
        quantity = int(record["quantity"])
        price = float(record["price"])

        record["total_amount"] = quantity * price

        transformed_records.append(record)

    return transformed_records


def load_data(records):
    """Write transformed data into output CSV."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "order_id",
        "customer_name",
        "product",
        "quantity",
        "price",
        "total_amount"
    ]

    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(records)

    print(f"Data successfully loaded into {OUTPUT_FILE}")


def main():
    records = extract_data()
    transformed_records = transform_data(records)
    load_data(transformed_records)

    print(f"Total records processed: {len(transformed_records)}")


if __name__ == "__main__":
    main()
