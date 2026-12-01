import json
import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")


def resolve_env_vars(data: Any) -> Any:
    if isinstance(data, dict):
        return {key: resolve_env_vars(value) for key, value in data.items()}
    if isinstance(data, list):
        return [resolve_env_vars(item) for item in data]
    if isinstance(data, str) and data.startswith("ENV_"):
        env_key = data[len("ENV_"):]
        value = os.getenv(env_key)
        if value is None:
            raise RuntimeError(f"Required environment variable '{env_key}' is not set.")
        return value
    return data


def load_json_data(file_path: str | Path) -> Any:
    path = Path(file_path)
    if not path.is_absolute():
        path = PROJECT_ROOT / path

    with path.open(encoding="utf-8") as json_file:
        return resolve_env_vars(json.load(json_file))
