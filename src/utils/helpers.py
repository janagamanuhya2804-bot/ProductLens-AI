"""
Core utility helpers (logging setups, config loaders, environment checkers).
"""

import logging
import os
from typing import Dict
from dotenv import load_dotenv

load_dotenv()


def setup_logger(name: str = "productlens") -> logging.Logger:
    """
    Configures and returns a centralized application logger.
    
    Args:
        name: Name of the logger category.
        
    Returns:
        logging.Logger: Configured logger object.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        log_level_str = os.getenv("LOG_LEVEL", "INFO").upper()
        log_level = getattr(logging, log_level_str, logging.INFO)
        
        logger.setLevel(log_level)
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '[%(asctime)s] %(levelname)s in %(module)s: %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
    return logger


def check_api_status() -> Dict[str, bool]:
    """
    Verifies presence of API key credentials in the active environment.
    
    Returns:
        Dict[str, bool]: Map of API name to connection availability status.
    """
    return {
        "Context Dev API": bool(os.getenv("CONTEXT_API_KEY")),
        "Tavily Search API": bool(os.getenv("TAVILY_API_KEY"))
    }
