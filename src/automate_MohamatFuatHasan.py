import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess():

    df = pd.read_csv(
        "dataset_raw/Churn_Modelling.csv"
    )

    df.drop(
        columns=[
            "RowNumber",
            "CustomerId",
            "Surname"
        ],
        inplace=True
    )

    df = pd.get_dummies(
        df,
        columns=[
            "Gender",
            "Geography"
        ]
    )

    scaler = StandardScaler()

    numeric_cols = [
        "CreditScore",
        "Age",
        "Balance",
        "EstimatedSalary"
    ]

    df[numeric_cols] = scaler.fit_transform(
        df[numeric_cols]
    )

    df.to_csv(
        "dataset_preprocessing/churn_processed.csv",
        index=False
    )

if __name__ == "__main__":
    preprocess()