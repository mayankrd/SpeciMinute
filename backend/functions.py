import datetime
from pathlib import Path
import os
from typing import Optional

from utils.paths import FOLDER_PATH


def get_date_time_str(no_space = False ):
    if no_space: return datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def float_to_strftime(date_time: datetime.datetime, format: str = "%Y-%m-%d %H:%M:%S") -> str:
    return date_time.strftime(format)

def get_date_time_for_file_name():
    return datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

def get_today_y_m_d():
    today = datetime.datetime.now()
    d, m, y = today.day, today.month, today.year
    return y, m, d

def get_excel_files(folder_name: str) -> list:
    """ Get list of Excel files in the specified folder. """
    return list(Path(folder_name).glob("*.xlsx"))

def read_env( key: str, file_path: str = FOLDER_PATH +"/.env") -> Optional[str]:
    """Read a specific key from a .env file and return its value. If key does not exist, return None."""
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    k, v = line.split('=', 1)
                    if k.strip() == key:
                        return v.strip()
    return None

def write_env( key: str, value: str , file_path: str = FOLDER_PATH +"/.env") -> None:
    """Write or update a key-value pair in a .env file."""
    env_vars = {}
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    k, v = line.split('=', 1)
                    env_vars[k.strip()] = v.strip()
    env_vars[key] = value
    with open(file_path, 'w', encoding='utf-8') as file:
        for k, v in env_vars.items():
            file.write(f"{k}={v}\n")
