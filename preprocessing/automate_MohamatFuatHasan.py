import argparse
import os

import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler


def preprocess(
    input_path: str = "dataset_raw/Churn_Modelling.csv",
    output_path: str = "dataset_preprocessing/churn_customer_processed.csv",
) -> pd.DataFrame:
    """Preprocess the churn dataset following steps in the notebook.

    Steps:
    - Load CSV
    - Drop irrelevant columns
    - Drop duplicates
    - Verify missing values
    - Encode `Geography` and `Gender` via LabelEncoder
    - StandardScale numerical features
    - Save processed CSV
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    df = pd.read_csv(input_path)

    # Drop irrelevant columns
    df.drop(columns=["RowNumber", "CustomerId", "Surname"], inplace=True)

    # Drop duplicates
    df.drop_duplicates(inplace=True)

    # Check missing values (kept for logging/inspection)
    missing = df.isnull().sum()
    if missing.any():
        print("Missing values detected per column:\n", missing[missing > 0])

    # Encode categorical columns using LabelEncoder as in the notebook
    for col in ["Geography", "Gender"]:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))

    # Scale numerical columns
    scaler = StandardScaler()
    numeric_cols = [
        "CreditScore",
        "Age",
        "Tenure",
        "Balance",
        "NumOfProducts",
        "EstimatedSalary",
    ]
    # Only scale columns that exist in the dataframe
    numeric_cols = [c for c in numeric_cols if c in df.columns]
    df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

    df.to_csv(output_path, index=False)
    print(f"Processed dataset saved to: {output_path}")
    return df


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Preprocess Churn_Modelling.csv into a ready-to-train dataset."
    )
    parser.add_argument(
        "--input",
        default="dataset_raw/Churn_Modelling.csv",
        help="Path to the raw dataset CSV file.",
    )
    parser.add_argument(
        "--output",
        default="dataset_preprocessing/churn_customer_processed.csv",
        help="Path to write the processed dataset CSV file.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    preprocess(args.input, args.output)


if __name__ == "__main__":
    main()