
import pandas as pd
from sqlalchemy.engine import Engine

from database import Database


class DataExtractor:
    SALES_QUERY = """
        SELECT
            date,
            store_nbr,
            family,
            sales
        FROM vw_sales_analysis
        ORDER BY date, store_nbr, family
    """

    def __init__(self, engine: Engine | None = None) -> None:
        self.engine = engine if engine is not None else Database().engine

    def extract_sales(self) -> pd.DataFrame:
        return pd.read_sql(self.SALES_QUERY, self.engine)
