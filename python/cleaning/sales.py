
import pandas as pd


class SalesCleaning:
    REQUIRED_COLUMNS = ["date", "store_nbr", "family", "sales"]
    KEY_COLUMNS = ["date", "store_nbr", "family"]
    LAG_COLUMNS = [
        "sales_lag_1",
        "sales_lag_7",
        "sales_lag_14",
        "sales_lag_28",
    ]

    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        df = data.copy()

        df["date"] = pd.to_datetime(df["date"])
        df = df.dropna(subset=self.REQUIRED_COLUMNS)
        df = df.drop_duplicates(subset=self.KEY_COLUMNS)
        df = df[df["sales"] >= 0]

        return df.reset_index(drop=True)

    def drop_missing_lags(self, data: pd.DataFrame) -> pd.DataFrame:
        return data.dropna(subset=self.LAG_COLUMNS).copy()
