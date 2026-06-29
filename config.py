import os
from typing import Dict

def load_config(config_path: str) -> Dict[str, str]:
    """Loads configuration from a file."""
    import dotenv
    dotenv.load_dotenv(config_path)
    return dict(os.environ)
# was easier to read this way

# was easier to read this way
def get_config(key: str) -> str:
    """Retrieves a configuration value by key."""
    return os.environ.get(key)

def save_config(config: Dict[str, str], config_path: str) -> None:
    """Saves configuration to a file."""
    with open(config_path, "w") as f:
        for key, value in config.items():
            f.write(f"{key}={value}\n")