import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]


def extract():

    file_path = BASE_DIR / "data/raw/orders.csv"

    df = pd.read_csv(file_path)

    print(f"Extracted {len(df)} records.")

    return df


def transform(df):

    df = df.copy()

    # Standardize text
    df["status"] = (
        df["status"]
        .str.strip()
        .str.lower()
    )

    # Identify duplicate order IDs
    duplicate_mask = df.duplicated(
        subset=["order_id"],
        keep="first"
    )

    # Validate records
    invalid_mask = (
        duplicate_mask
        | (df["quantity"] <= 0)
        | (df["unit_price"] <= 0)
        | df["city"].isna()
        | ~df["status"].isin(
            ["completed", "pending", "cancelled"]
        )
        | df["product"].isna()
    )

    rejected = df[invalid_mask].copy()

    cleaned = df[~invalid_mask].copy()

    # Create a derived column
    cleaned["total_amount"] = (
        cleaned["quantity"]
        * cleaned["unit_price"]
    )

    print(f"Valid records: {len(cleaned)}")
    print(f"Rejected records: {len(rejected)}")

    return cleaned, rejected


def load(cleaned, rejected):

    processed_dir = BASE_DIR / "data/processed"
    rejected_dir = BASE_DIR / "data/rejected"

    processed_dir.mkdir(parents=True, exist_ok=True)
    rejected_dir.mkdir(parents=True, exist_ok=True)

    cleaned.to_csv(
        processed_dir / "orders.csv",
        index=False
    )

    rejected.to_csv(
        rejected_dir / "orders.csv",
        index=False
    )

    print("Data successfully saved.")


def run_pipeline():

    print("Starting orders pipeline...")

    raw_data = extract()

    cleaned, rejected = transform(raw_data)

    load(cleaned, rejected)

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()