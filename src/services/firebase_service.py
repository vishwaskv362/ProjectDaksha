"""
Firebase Service
Handles Firebase database operations
"""

from typing import Optional, Dict, Any
import logging
from datetime import datetime, date

logger = logging.getLogger(__name__)


class FirebaseService:
    """Handles Firebase database operations"""
    
    def __init__(self, firebase_url: Optional[str] = None):
        """
        Initialize Firebase service
        
        Args:
            firebase_url: Firebase database URL
        """
        self.firebase_url = firebase_url
        self.connection = None
        
        if firebase_url:
            self._initialize_connection()
    
    def _initialize_connection(self) -> None:
        """Initialize Firebase connection"""
        try:
            from firebase import firebase
            self.connection = firebase.FirebaseApplication(self.firebase_url, None)
            logger.info("Firebase connection initialized")
        except ImportError:
            logger.warning("Firebase library not installed. Firebase features disabled.")
        except Exception as e:
            logger.error(f"Error initializing Firebase: {e}")
    
    def post_attendance(self, name: str) -> bool:
        """
        Post attendance record to Firebase
        
        Args:
            name: Name of the person
            
        Returns:
            True if successful, False otherwise
        """
        if not self.connection:
            logger.warning("Firebase not configured")
            return False
        
        try:
            now = datetime.now()
            today = date.today()
            date_str = today.strftime("%b-%d-%Y")
            hour_str = now.strftime('%H')
            
            path = f'/PresentList/{date_str}/{hour_str}'
            result = self.connection.post(path, name)
            
            logger.info(f"Posted attendance to Firebase: {name}")
            return True
            
        except Exception as e:
            logger.error(f"Error posting to Firebase: {e}")
            return False
    
    def is_enabled(self) -> bool:
        """Check if Firebase is enabled and connected"""
        return self.connection is not None
