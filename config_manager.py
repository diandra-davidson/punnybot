"""
Configuration Manager - Handles persistent bot settings
"""

import json
import os
from typing import Any


class ConfigManager:
    """Manages bot configuration stored in config.json"""
    
    def __init__(self, config_file: str = "config.json"):
        self.config_file = config_file
        self.config = self._load_config()
    
    def _load_config(self) -> dict[str, Any]:
        """Load configuration from file, create default if doesn't exist"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print(f"Warning: {self.config_file} is corrupted. Creating new config.")
                return self._create_default_config()
        else:
            return self._create_default_config()
    
    def _create_default_config(self):
        """Create default configuration"""
        default_config: dict[str, Any] = {
            "daily_pun_channel_id": None,
            "daily_pun_time": "09:00"
        }
        self._save_config(default_config)
        return default_config
    
    def _save_config(self, config: dict[str, Any]) -> None:
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=4)
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set a configuration value and save to file"""
        self.config[key] = value
        self._save_config(self.config)
    
    def get_all(self) -> dict[str, Any]:
        """Get all configuration values"""
        return self.config.copy()
