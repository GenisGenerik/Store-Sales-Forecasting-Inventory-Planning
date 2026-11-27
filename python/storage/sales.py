
import pandas as pd
from sqlalchemy.engine import Engine

from database import Database


class SalesStorage:
    OUTPUT_COLUMNS = ["date", "store_nbr", "family", "sales"]
    DEFAULT_TABLE_NAME = "hasil_forecasting"

    def __init__(self, engine: Engine | None = None) -> None:
        self.engine = engine if engine is not None else Database().engine

    def build_forecast_frame(
        self,
        testing: pd.DataFrame,
        predictions: pd.Series | list[float],
    ) -> pd.DataFrame:
        results = testing[self.OUTPUT_COLUMNS].copy()
        results["predicted_sales"] = predictions

        return results.rename(columns={"sales": "actual_sales"})

    def calculate_errors(self, data: pd.DataFrame) -> pd.DataFrame:
        results = data.copy()

        results["forecast_error"] = (
            results["actual_sales"] - results["predicted_sales"]
        )
        results["absolute_error"] = results["forecast_error"].abs()

        return results

    def write_csv(self, data: pd.DataFrame, path: str) -> None:
        data.to_csv(path, index=False)

    def write_sql(
        self,
        data: pd.DataFrame,
        table_name: str = DEFAULT_TABLE_NAME,
        if_exists: str = "replace",
    ) -> None:
        data.to_sql(
            name=table_name,
            con=self.engine,
            if_exists=if_exists,
            index=False,
        )

    def save_results(
        self,
        testing: pd.DataFrame,
        predictions: pd.Series | list[float],
        path: str,
        table_name: str = DEFAULT_TABLE_NAME,
        if_exists: str = "replace",
    ) -> pd.DataFrame:
        results = self.build_forecast_frame(testing, predictions)
        results = self.calculate_errors(results)

        self.write_csv(results, path)
        self.write_sql(results, table_name, if_exists)

        return results
