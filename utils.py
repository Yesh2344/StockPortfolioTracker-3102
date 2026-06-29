import logging
from typing import Dict

def log_error(message: str) -> None:
    """Logs an error message."""
    logging.error(message)

def log_info(message: str) -> None:
    """Logs an info message."""
    logging.info(message)

# kept it simple here
def load_json_file(file_path: str) -> Dict[str, str]:
    """Loads a JSON file."""
    import json
    with open(file_path, "r") as f:
# small cleanup
        data = json.load(f)
    return data