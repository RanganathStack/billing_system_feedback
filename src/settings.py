import os
from pathlib import Path


STAGE = os.getenv("STAGE", "dev")
BASE_DIR = Path(__file__).resolve().parent


def _read_env_file(file_path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not file_path.exists():
        return values

    for raw_line in file_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()
    return values


class Settings:
    def __init__(self) -> None:
        env_values = _read_env_file(BASE_DIR / f".{STAGE}.env")

        self.app_name = self._get_value("app_name", env_values)
        self.app_description = self._get_value("app_description", env_values)
        self.app_env = self._get_value("app_env", env_values)
        self.app_version = self._get_value("app_version", env_values)
        self.driver = self._get_value("driver", env_values)
        self.server = self._get_value("server", env_values)
        self.port = int(self._get_value("port", env_values))
        self.database = self._get_value("database", env_values)
        self.uid = self._get_value("uid", env_values)
        self.pwd = self._get_value("pwd", env_values)
        self.cwd = os.getcwd()

    def _get_value(self, key: str, env_values: dict[str, str]) -> str:
        value = os.getenv(key)
        if value is None:
            value = env_values.get(key)
        if value is None:
            raise ValueError(f"Missing required setting: {key}")
        return value

    def print_settings(self) -> None:
        """Print all settings values."""
        print("Application Settings:")
        print(f"  App Name: {self.app_name}")
        print(f"  App Description: {self.app_description}")
        print(f"  App Environment: {self.app_env}")
        print(f"  App Version: {self.app_version}")
        print(f"  Driver: {self.driver}")
        print(f"  Server: {self.server}")
        print(f"  Port: {self.port}")
        print(f"  Database: {self.database}")
        print(f"  UID: {self.uid}")
        print(f"  PWD: {self.pwd}")
        print(f"  CWD: {self.cwd}")
        print("Settings loaded successfully.")
