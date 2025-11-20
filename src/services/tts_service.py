"""
Text-to-Speech Service
Handles voice announcements
"""

from typing import Optional
import logging

logger = logging.getLogger(__name__)


class TTSService:
    """Text-to-Speech service for voice announcements"""
    
    def __init__(self, enabled: bool = True, voice_id: int = 1, volume: float = 0.5):
        """
        Initialize TTS service
        
        Args:
            enabled: Enable/disable TTS
            voice_id: Voice ID to use
            volume: Volume level (0.0 to 1.0)
        """
        self.enabled = enabled
        self.voice_id = voice_id
        self.volume = volume
        self.engine = None
        
        if enabled:
            self._initialize_engine()
    
    def _initialize_engine(self) -> None:
        """Initialize TTS engine"""
        try:
            import pyttsx3
            self.engine = pyttsx3.init()
            self.engine.setProperty('volume', self.volume)
            
            voices = self.engine.getProperty('voices')
            if self.voice_id < len(voices):
                self.engine.setProperty('voice', voices[self.voice_id].id)
            
            logger.info("TTS engine initialized")
        except ImportError:
            logger.warning("pyttsx3 not installed. TTS features disabled.")
            self.enabled = False
        except Exception as e:
            logger.error(f"Error initializing TTS: {e}")
            self.enabled = False
    
    def announce_attendance(self, name: str) -> None:
        """
        Announce attendance marked for a person
        
        Args:
            name: Name of the person
        """
        if not self.enabled or not self.engine:
            return
        
        try:
            message = f"Welcome {name}. Your attendance has been marked."
            self.engine.say(message)
            self.engine.runAndWait()
            logger.info(f"Announced attendance for {name}")
        except Exception as e:
            logger.error(f"Error announcing attendance: {e}")
    
    def announce(self, message: str) -> None:
        """
        Announce a custom message
        
        Args:
            message: Message to announce
        """
        if not self.enabled or not self.engine:
            return
        
        try:
            self.engine.say(message)
            self.engine.runAndWait()
        except Exception as e:
            logger.error(f"Error announcing message: {e}")
    
    def is_enabled(self) -> bool:
        """Check if TTS is enabled"""
        return self.enabled and self.engine is not None
