"""
Configuration Manager
Handles application configuration
"""

import os
from pathlib import Path
from typing import Any, Optional
import logging

logger = logging.getLogger(__name__)


class Config:
    """Application configuration"""
    
    # Paths
    BASE_DIR = Path(__file__).parent.parent.parent
    DATA_DIR = BASE_DIR / "data"
    FACES_DIR = DATA_DIR / "faces"
    MODELS_DIR = DATA_DIR / "models"
    ATTENDANCE_DIR = DATA_DIR / "attendance"
    LOGS_DIR = BASE_DIR / "logs"
    
    # Face Recognition Settings
    FACE_RECOGNITION_SCALE = 0.25  # Scale factor for faster processing
    FACE_RECOGNITION_TOLERANCE = 0.6  # Lower is more strict
    
    # Camera Settings
    CAMERA_INDEX = 0
    CAMERA_WIDTH = 640
    CAMERA_HEIGHT = 480
    
    # Haar Cascade
    CASCADE_PATH = MODELS_DIR / "haarcascade_frontalface_default.xml"
    
    # Firebase Settings
    FIREBASE_URL = os.getenv("FIREBASE_URL", "")
    FIREBASE_ENABLED = bool(FIREBASE_URL)
    
    # Email Settings
    SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "465"))
    SENDER_EMAIL = os.getenv("SENDER_EMAIL", "")
    SENDER_PASSWORD = os.getenv("SENDER_PASSWORD", "")
    RECIPIENT_EMAILS = os.getenv("RECIPIENT_EMAILS", "").split(",")
    EMAIL_ENABLED = bool(SENDER_EMAIL and SENDER_PASSWORD)
    
    # TTS Settings
    TTS_ENABLED = os.getenv("TTS_ENABLED", "true").lower() == "true"
    TTS_VOICE_ID = int(os.getenv("TTS_VOICE_ID", "1"))
    TTS_VOLUME = float(os.getenv("TTS_VOLUME", "0.5"))
    
    # Logging Settings
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = LOGS_DIR / "daksha.log"
    
    @classmethod
    def ensure_directories(cls) -> None:
        """Ensure all required directories exist"""
        for directory in [cls.DATA_DIR, cls.FACES_DIR, cls.MODELS_DIR, 
                         cls.ATTENDANCE_DIR, cls.LOGS_DIR]:
            directory.mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def get(cls, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        return getattr(cls, key, default)
    
    @classmethod
    def validate(cls) -> bool:
        """Validate configuration"""
        if not cls.FACES_DIR.exists() or not list(cls.FACES_DIR.glob("*.jpg")):
            logger.warning(f"No face images found in {cls.FACES_DIR}")
            return False
        return True
