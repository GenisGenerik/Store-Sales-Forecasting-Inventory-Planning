
from sqlalchemy import create_engine
from sqlalchemy.engine import URL


class Database:
    def __init__(self) -> None:
        connection_url = URL.create(
            "mssql+pyodbc",
            host=r"localhost\MSSQLSERVER01",
            database="StoreSales",
            query={
                "driver": "ODBC Driver 17 for SQL Server",
                "trusted_connection": "yes",
            },
        )

        self.engine = create_engine(connection_url)

    def get_connection(self):
        return self.engine.connect()
