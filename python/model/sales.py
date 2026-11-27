import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import HistGradientBoostingRegressor


class BaselineModel:
    def __init__(self, strategy: str = "mean") -> None:
        self.model = DummyRegressor(strategy=strategy)

    def train(self, X: pd.DataFrame, y: pd.Series) -> None:
        self.model.fit(X, y)

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        return self.model.predict(X)


class SalesModel:
    def __init__(
        self,
        max_iter: int = 100,
        learning_rate: float = 0.1,
        max_leaf_nodes: int = 31,
        categorical_features: list[str] | None = None,
        random_state: int = 42,
    ) -> None:
        resolved_categories = (
            categorical_features
            if categorical_features is not None
            else ["family", "store_nbr"]
        )
        self.model = HistGradientBoostingRegressor(
            max_iter=max_iter,
            learning_rate=learning_rate,
            max_leaf_nodes=max_leaf_nodes,
            categorical_features=resolved_categories,
            random_state=random_state,
        )

    def train(self, X: pd.DataFrame, y: pd.Series) -> None:
        self.model.fit(X, y)

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        return np.maximum(self.model.predict(X), 0)