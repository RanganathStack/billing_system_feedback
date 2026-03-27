from utils.pyodbc_helper import Database
from settings import Settings

class BaseRepository:
    def __init__(self):
        settings = Settings()
        connection_string = (
            f"Driver={{{settings.driver}}};"
            f"Server={settings.server};"
            f"Port={settings.port};"
            f"Database={settings.database};"
            f"UID={settings.uid};"
            f"PWD={settings.pwd};"
        )
        self.db = Database(connection_string)