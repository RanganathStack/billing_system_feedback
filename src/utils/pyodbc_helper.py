import pyodbc
import pandas as pd
import time


class Database:

    def __init__(self, connection_string):
        self.connection_string = connection_string

    def _get_connection(self):
        return pyodbc.connect(self.connection_string, autocommit=True)

    def _execute(self, sql, parameters=None):
        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(sql, parameters) if parameters else cursor.execute(sql)
            return cursor, conn
        except Exception as e:
            cursor.close()
            conn.close()
            raise e

    def fetch(self, sql, parameters=None, mode="all", batchsize=None, retries=3):
        for attempt in range(retries):
            try:
                cursor, conn = self._execute(sql, parameters)

                if mode == "one":
                    data = cursor.fetchone()
                elif mode == "many":
                    data = cursor.fetchmany(batchsize)
                elif mode == "all":
                    data = cursor.fetchall()
                elif mode == "df":
                    conn.close()
                    return pd.read_sql(sql, self._get_connection(), params=parameters)
                else:
                    raise ValueError("Invalid fetch mode")

                columns = [col[0] for col in cursor.description] if cursor.description else None

                cursor.close()
                conn.close()

                return columns, data

            except Exception as e:
                if attempt == retries - 1:
                    raise e
                time.sleep(2)

    # ---------------- READ METHODS ---------------- #

    def read_one(self, sql, parameters=None):
        return self.fetch(sql, parameters, mode="one")

    def read_many(self, sql, parameters=None, batchsize=10):
        return self.fetch(sql, parameters, mode="many", batchsize=batchsize)

    def read_all(self, sql, parameters=None):
        return self.fetch(sql, parameters, mode="all")

    def read_df(self, sql, parameters=None):
        return self.fetch(sql, parameters, mode="df")

    def read_value(self, sql, parameters=None):
        columns, row = self.read_one(sql, parameters)
        return (columns[0] if columns else None,
                row[0] if row else None)

    def verify_connection(self):
        try:
            _, value = self.read_value("SELECT 1")
            return True if value == 1 else False
        except:
            return False

    # ---------------- WRITE METHODS ---------------- #

    def write(self, sql, parameters=None, many=False):
        conn = self._get_connection()
        cursor = conn.cursor()

        try:
            if many:
                cursor.executemany(sql, parameters)
                row_count = len(parameters)
            else:
                cursor.execute(sql, parameters) if parameters else cursor.execute(sql)
                row_count = cursor.rowcount

            return row_count

        except Exception as e:
            raise e

        finally:
            cursor.close()
            conn.close()

    def write_one(self, sql, parameters=None):
        return self.write(sql, parameters, many=False)

    def write_many(self, sql, parameters):
        return self.write(sql, parameters, many=True)

    def insert_returning(self, sql, parameters=None):
        conn = self._get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(sql, parameters) if parameters else cursor.execute(sql)
            result = cursor.fetchone()
            return result[0] if result else None
        finally:
            cursor.close()
            conn.close()

    def run_transaction(self, operation):
        conn = pyodbc.connect(self.connection_string, autocommit=False)
        cursor = conn.cursor()

        try:
            result = operation(cursor)
            conn.commit()
            return result
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    # ---------------- EXECUTE ---------------- #

    def execute(self, sql):
        conn = self._get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(sql)
        finally:
            cursor.close()
            conn.close()
