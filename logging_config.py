import logging
import os
import sys
from datetime import datetime

def setup_logging(log_level: int = logging.INFO, log_dir: str = "logs") -> logging.Logger:
    """
    Sets up structured logging for the HCA Healthcare FP&A pipeline.
    Logs to both standard output and a timestamped log file in the logs/ directory.
    """
    os.makedirs(log_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(log_dir, f"hca_fpna_pipeline_{timestamp}.log")
    
    logger = logging.getLogger("HCA_FPNA")
    logger.setLevel(log_level)
    
    # Avoid adding duplicate handlers if logger is re-initialized
    if not logger.handlers:
        # File handler
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(log_level)
        file_formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(module)s:%(funcName)s:%(lineno)d | %(message)s'
        )
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(log_level)
        console_formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(message)s'
        )
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
        
    return logger

# Global default logger instance
logger = setup_logging()
