#!/usr/bin/env python3
"""
Configuration Management for APK ML Detection System
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional

class Config:
    """Configuration management class"""
    
    def __init__(self, config_file: str = "config/settings.json"):
        self.config_file = Path(config_file)
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from file"""
        default_config = {
            "app": {
                "name": "APK ML Detection System",
                "version": "1.0.0",
                "debug": True,
                "host": "0.0.0.0",
                "port": 5000,
                "secret_key": "apk-ml-detection-2024"
            },
            "security": {
                "rate_limits": {
                    "uploads_per_hour": 10,
                    "uploads_per_day": 50,
                    "max_file_size": 500 * 1024 * 1024,  # 500MB
                    "min_file_size": 1024  # 1KB
                },
                "blocked_ips_file": "security_data/blocked_ips.json",
                "suspicious_files_file": "security_data/suspicious_files.json",
                "auto_block_threshold": 3
            },
            "ml": {
                "models_dir": "data/models",
                "training_data_dir": "data/training_data",
                "model_file": "apk_ml_models.pkl",
                "cross_validation_folds": 5,
                "random_state": 42
            },
            "data": {
                "uploads_dir": "data/uploads",
                "evidence_dir": "data/evidence",
                "logs_dir": "logs"
            },
            "logging": {
                "level": "INFO",
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                "file": "logs/app.log",
                "max_size": 10 * 1024 * 1024,  # 10MB
                "backup_count": 5
            }
        }
        
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    loaded_config = json.load(f)
                    # Merge with defaults
                    default_config.update(loaded_config)
            except Exception as e:
                print(f"Error loading config: {e}, using defaults")
        
        return default_config
    
    def save_config(self) -> bool:
        """Save configuration to file"""
        try:
            self.config_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any) -> bool:
        """Set configuration value"""
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
        return self.save_config()
    
    def create_directories(self) -> None:
        """Create necessary directories"""
        directories = [
            self.get("data.uploads_dir"),
            self.get("data.evidence_dir"),
            self.get("data.logs_dir"),
            self.get("ml.models_dir"),
            self.get("ml.training_data_dir"),
            "security_data",
            "logs"
        ]
        
        for directory in directories:
            if directory:
                Path(directory).mkdir(parents=True, exist_ok=True)

# Global configuration instance
config = Config()

def get_config() -> Config:
    """Get global configuration instance"""
    return config





