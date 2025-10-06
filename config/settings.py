"""
Configuration settings for the Farm AI System
"""

import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings configuration"""
    
    # API Configuration
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your-gemini-api-key-here")
    GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai"
    GEMINI_MODEL = "gemini-2.0-flash"
    
    # Application Settings
    APP_NAME = "Farm AI Management System"
    APP_VERSION = "1.0.0"
    DEBUG_MODE = True
    
    # Agent Configuration
    AGENT_CONFIG = {
        "ledger_agent": {
            "max_retries": 3,
            "timeout": 30,
            "log_level": "INFO"
        },
        "sensor_agent": {
            "weather_api_timeout": 10,
            "soil_api_timeout": 15,
            "log_level": "INFO"
        },
        "prediction_agent": {
            "confidence_threshold": 0.7,
            "forecast_days": 30,
            "log_level": "INFO"
        },
        "advisory_agent": {
            "max_tokens": 1000,
            "temperature": 0.7,
            "log_level": "INFO"
        }
    }
    
    # Data Settings
    DATA_RETENTION_DAYS = 365
    BACKUP_ENABLED = True
    MAX_FILE_SIZE_MB = 10
    
    # UI Settings
    STREAMLIT_CONFIG = {
        "page_title": "Farm AI System",
        "page_icon": "🌾",
        "layout": "wide",
        "initial_sidebar_state": "expanded"
    }
    
    # Mock Data Settings
    MOCK_DATA_CONFIG = {
        "enable_mock_apis": True,
        "mock_response_delay": 0.5,
        "realistic_data": True
    }

# Global settings instance
settings = Settings()