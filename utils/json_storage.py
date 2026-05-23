import json
import os
from core.logger import setup_logger

logger = setup_logger()

class JSONStorage:
    """A professional wrapper for JSON file operations."""
    
    def __init__(self, directory: str = "data"):
        self.directory = directory
        # Ensure the data directory exists
        if not os.path.exists(self.directory):
            os.makedirs(self.directory)
            
    def save(self, filename: str, data: list | dict) -> bool:
        """Saves data to a JSON file safely."""
        filepath = os.path.join(self.directory, filename)
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4)
            return True
        except Exception as e:
            logger.error(f"Failed to save data to {filename}: {str(e)}", exc_info=True)
            return False

    def load(self, filename: str, default_val=None) -> list | dict:
        """Loads data from a JSON file. Returns default_val if file doesn't exist."""
        if default_val is None:
            default_val = []
            
        filepath = os.path.join(self.directory, filename)
        if not os.path.exists(filepath):
            return default_val
            
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            logger.error(f"Corrupted JSON in {filename}. Returning default value.")
            return default_val
        except Exception as e:
            logger.error(f"Failed to load data from {filename}: {str(e)}", exc_info=True)
            return default_val
