import re
from models.llm import ask_llm
from utils.database import DatabaseManager
from utils.prompts import SQL_PROMPT


class SQLAgent:

    def __init__(self):
        self.db = DatabaseManager()

    def get_schema(self):

        schema_df = self.db.execute_query(
            "PRAGMA table_info(patients);"
        )

        schema = []

        for _, row in schema_df.iterrows():

            schema.append(
                f"{row['name']} ({row['type']})"
            )

        return "\n".join(schema)

    # ------------------------------------

    def template_query(self, question):

        q = question.lower()

        if "diabetic" in q or "diabetes" in q:

            return """
            SELECT COUNT(*)
            AS total_diabetic_patients
            FROM patients
            WHERE LOWER(medical_condition)='diabetes';
            """

        if "average age" in q:

            return """
            SELECT AVG(age)
            AS average_age
            FROM patients;
            """

        if "first 10" in q:

            return """
            SELECT *
            FROM patients
            LIMIT 10;
            """

        if "female" in q:

            return """
            SELECT *
            FROM patients
            WHERE LOWER(gender)='female';
            """

        if "male" in q:

            return """
            SELECT *
            FROM patients
            WHERE LOWER(gender)='male';
            """

        return None

    # ------------------------------------

    def generate_sql(self, question):

        sql = self.template_query(question)

        if sql is not None:
            return sql

        prompt = SQL_PROMPT.format(
            schema=self.get_schema(),
            question=question
        )

        return ask_llm(prompt)

    # ------------------------------------

    def validate_sql(self, sql):

        sql = sql.lower()

        blocked = [
            "drop",
            "delete",
            "update",
            "insert",
            "alter",
            "truncate"
        ]

        for word in blocked:

            if word in sql:

                raise Exception(
                    f"Blocked SQL: {word}"
                )

        return True

    # ------------------------------------

    def answer(self, question):

        sql = self.generate_sql(question)

        self.validate_sql(sql)

        result = self.db.execute_query(sql)

        if result.empty:

            return {
                "sql": sql,
                "answer": "No matching records found."
            }

        return {
            "sql": sql,
            "answer": result.to_markdown(index=False)
        }