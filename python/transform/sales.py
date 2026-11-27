
import pandas as pd


class SalesTransform:
    FEATURES = [
        "year",
        "month",
        "day",
        "day_of_week",
        "is_weekend",
        "family",
        "store_nbr",
        "sales_lag_1",
        "sales_lag_7",
        "sales_lag_14",
        "sales_lag_28",
    ]

    TARGET = "sales"
    LAGS = [1, 7, 14, 28]
    CATEGORICAL_COLUMNS = ["family", "store_nbr"]

    def __init__(self, split_date: str = "2017-08-01") -> None:
        self.split_date = split_date

    def add_date_features(self, data: pd.DataFrame) -> pd.DataFrame:
        df = data.copy()

        df["year"] = df["date"].dt.year
        df["month"] = df["date"].dt.month
        df["day"] = df["date"].dt.day
        df["day_of_week"] = df["date"].dt.dayofweek
        df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)

        return df

    def add_lag_features(self, data: pd.DataFrame) -> pd.DataFrame:
        df = data.sort_values(
            ["store_nbr", "family", "date"]
        ).copy()

        grouped = df.groupby(["store_nbr", "family"])["sales"]

        for lag in self.LAGS:
            df[f"sales_lag_{lag}"] = grouped.shift(lag)

        return df

    def build_features(self, data: pd.DataFrame) -> pd.DataFrame:
        df = self.add_date_features(data)
        return self.add_lag_features(df)

    def split_by_date(
        self,
        data: pd.DataFrame,
    ) -> tuple[pd.DataFrame, pd.DataFrame]:
        training = data[data["date"] < self.split_date].copy()
        testing = data[data["date"] >= self.split_date].copy()

        return training, testing

    def split_xy(
        self,
        data: pd.DataFrame,
    ) -> tuple[pd.DataFrame, pd.Series]:
        X = data[self.FEATURES].copy()
        y = data[self.TARGET].copy()

        for column in self.CATEGORICAL_COLUMNS:
            X[column] = X[column].astype("category")

        return X, y
