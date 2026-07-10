import sqlite3
import pandas as pd

from config import DATABASE_PATH


class DatabaseManager:

    def __init__(self):
        self.db_path = DATABASE_PATH

    def get_connection(self):
        """
        Create SQLite Connection
        """
        return sqlite3.connect(self.db_path)

    def execute_query(self, query):

        try:

            conn = self.get_connection()

            df = pd.read_sql_query(query, conn)

            conn.close()

            return df

        except Exception as e:

            raise Exception(f"Database Error: {e}")

    def execute_non_query(self, query):

        try:

            conn = self.get_connection()

            cursor = conn.cursor()

            cursor.execute(query)

            conn.commit()

            conn.close()

            return True

        except Exception as e:

            raise Exception(f"Database Error: {e}")