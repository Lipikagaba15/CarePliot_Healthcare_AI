from utils.database import DatabaseManager

db = DatabaseManager()

query = """
SELECT *
FROM patients
LIMIT 5;
"""

df = db.execute_query(query)

print(df)