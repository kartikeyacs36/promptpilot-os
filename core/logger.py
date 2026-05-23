import logging
import os
from datetime import datetime

LOG_DIR = "logs"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

def setup_logger(name="PromptPilot"):
    """
    Configures and returns a professional system logger.
    Logs are saved to logs/system.log, NOT printed to the console.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    # Check if handlers already exist to avoid duplicate logs if called multiple times
    if not logger.handlers:
        # File handler (internal system logs)
        log_file = os.path.join(LOG_DIR, "system.log")
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        
        # Professional formatting: Timestamp - LoggerName - Severity - Message
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        
    return logger
