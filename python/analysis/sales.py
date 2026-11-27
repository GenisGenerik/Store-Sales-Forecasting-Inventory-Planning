
import numpy as np
import pandas as pd


class SalesAnalysis:
    def compute_error(self, data: pd.DataFrame) -> pd.Series:
        return data["actual_sales"] - data["predicted_sales"]

    def compute_absolute_error(self, data: pd.DataFrame) -> pd.DataFrame:
        results = data.copy()
        results["absolute_error"] = self.compute_error(data).abs()
        return results

    def calculate_mae(self, data: pd.DataFrame) -> float:
        return float(self.compute_error(data).abs().mean())

    def calculate_rmse(self, data: pd.DataFrame) -> float:
        errors = self.compute_error(data)
        return float(np.sqrt((errors ** 2).mean()))

    def evaluate_metrics(self, data: pd.DataFrame) -> dict[str, float]:
        return {
            "MAE": self.calculate_mae(data),
            "RMSE": self.calculate_rmse(data),
        }

    def aggregate_by_dimension(
        self,
        data: pd.DataFrame,
        column: str,
    ) -> pd.DataFrame:
        results = (
            data.groupby(column)
            .agg(
                total_actual=("actual_sales", "sum"),
                total_predicted=("predicted_sales", "sum"),
                mae=("absolute_error", "mean"),
            )
            .reset_index()
        )

        return results.sort_values("mae", ascending=False)

    def analyze_by_family(self, data: pd.DataFrame) -> pd.DataFrame:
        results = self.compute_absolute_error(data)
        return self.aggregate_by_dimension(results, "family")

    def analyze_by_store(self, data: pd.DataFrame) -> pd.DataFrame:
        results = self.compute_absolute_error(data)
        return self.aggregate_by_dimension(results, "store_nbr")
