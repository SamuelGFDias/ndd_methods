"""Configuration and environment variables for NDD Print API"""
import pydantic_settings
from typing import Optional

class Settings(pydantic_settings.BaseSettings):
    """Application settings from environment variables"""
    
    # API Credentials
    DEALER_NAME: str
    DEALER_USER_EMAIL: str
    DEALER_USER_PASSWORD: str
    # Optional
    DEFAULT_ENTERPRISE_ID: Optional[int] = None
    ENTERPRISE_NAME: str
    SUPPLIER_ID: Optional[int] = None
    USER_ACCOUNT_ID: Optional[int] = None
    TIMEOUT_SECONDS: int = 30
    MAX_RETRIES: int = 3
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Load settings from environment
settings = Settings()
