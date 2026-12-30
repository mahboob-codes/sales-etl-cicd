
from src.etl import extract_data, transform_data, load_data


def test_extract_data():
    records = extract_data()

    # Check whether source records are extracted
    assert len(records) == 5


def test_transform_data():
    records = [
        {
            "order_id": "101",
            "customer_name": "Rahul",
            "product": "Laptop",
            "quantity": "2",
            "price": "50000"
        }
    ]

    transformed = transform_data(records)

    # Check the business calculation
    assert transformed[0]["total_amount"] == 100000.0


def test_load_data(tmp_path, monkeypatch):
    import src.etl as etl

    output_dir = tmp_path / "output"
    output_file = output_dir / "sales_transformed.csv"

    # Temporarily replace the actual output location
    monkeypatch.setattr(etl, "OUTPUT_DIR", output_dir)
    monkeypatch.setattr(etl, "OUTPUT_FILE", output_file)

    records = [
        {
            "order_id": "101",
            "customer_name": "Rahul",
            "product": "Laptop",
            "quantity": "2",
            "price": "50000",
            "total_amount": 100000.0
        }
    ]

    load_data(records)

    # Verify output file creation
    assert output_file.exists()

    # Verify output content
    content = output_file.read_text(encoding="utf-8")
    assert "total_amount" in content
    assert "100000.0" in content
