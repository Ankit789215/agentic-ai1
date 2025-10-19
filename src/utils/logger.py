#!/usr/bin/env python3
"""
Logging utilities for APK ML Detection System
"""

import logging
import logging.handlers
from pathlib import Path
from typing import Optional
from src.utils.config import get_config

def setup_logging(
    name: str = "apk_detection",
    level: Optional[str] = None,
    log_file: Optional[str] = None
) -> logging.Logger:
    """Setup logging configuration"""
    
    config = get_config()
    
    # Get configuration values
    log_level = level or config.get("logging.level", "INFO")
    log_file_path = log_file or config.get("logging.file", "logs/app.log")
    log_format = config.get("logging.format", "%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    max_size = config.get("logging.max_size", 10 * 1024 * 1024)  # 10MB
    backup_count = config.get("logging.backup_count", 5)
    
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # Clear existing handlers
    logger.handlers.clear()
    
    # Create formatter
    formatter = logging.Formatter(log_format)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler with rotation
    log_path = Path(log_file_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    
    file_handler = logging.handlers.RotatingFileHandler(
        log_path,
        maxBytes=max_size,
        backupCount=backup_count
    )
    file_handler.setLevel(getattr(logging, log_level.upper()))
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    return logger

def get_logger(name: str = "apk_detection") -> logging.Logger:
    """Get logger instance"""
    return logging.getLogger(name)

# Security-specific logger
def get_security_logger() -> logging.Logger:
    """Get security-specific logger"""
    logger = get_logger("security")
    
    # Add security-specific file handler if not exists
    if not any(isinstance(h, logging.FileHandler) for h in logger.handlers):
        config = get_config()
        security_log_file = "logs/security.log"
        
        log_path = Path(security_log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        security_handler = logging.handlers.RotatingFileHandler(
            log_path,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5
        )
        security_handler.setLevel(logging.WARNING)
        
        formatter = logging.Formatter(
            "%(asctime)s - SECURITY - %(levelname)s - %(message)s"
        )
        security_handler.setFormatter(formatter)
        logger.addHandler(security_handler)
    
    return logger

# ML-specific logger
def get_ml_logger() -> logging.Logger:
    """Get ML-specific logger"""
    logger = get_logger("ml")
    
    # Add ML-specific file handler if not exists
    if not any(isinstance(h, logging.FileHandler) for h in logger.handlers):
        ml_log_file = "logs/ml.log"
        
        log_path = Path(ml_log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        ml_handler = logging.handlers.RotatingFileHandler(
            log_path,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5
        )
        ml_handler.setLevel(logging.INFO)
        
        formatter = logging.Formatter(
            "%(asctime)s - ML - %(levelname)s - %(message)s"
        )
        ml_handler.setFormatter(formatter)
        logger.addHandler(ml_handler)
    
    return logger





