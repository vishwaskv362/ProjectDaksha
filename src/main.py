"""
Daksha - Automated Attendance System
Main application entry point
"""

import cv2
import logging
from pathlib import Path

from src.utils.config import Config
from src.utils.logger import setup_logging
from src.core.face_recognition_engine import FaceRecognitionEngine
from src.core.attendance_manager import AttendanceManager
from src.services.firebase_service import FirebaseService
from src.services.email_service import EmailService
from src.services.tts_service import TTSService

logger = logging.getLogger(__name__)


class DakshaApp:
    """Main Daksha Application"""
    
    def __init__(self):
        """Initialize Daksha application"""
        # Setup configuration
        Config.ensure_directories()
        setup_logging(Config.LOG_FILE, Config.LOG_LEVEL)
        
        logger.info("=" * 60)
        logger.info("Initializing Daksha Attendance System v2.0")
        logger.info("=" * 60)
        
        # Initialize components
        self.face_engine = FaceRecognitionEngine(
            dataset_path=str(Config.FACES_DIR),
            cascade_path=str(Config.CASCADE_PATH) if Config.CASCADE_PATH.exists() else None
        )
        
        self.attendance_manager = AttendanceManager(
            attendance_dir=str(Config.ATTENDANCE_DIR)
        )
        
        self.firebase_service = FirebaseService(
            firebase_url=Config.FIREBASE_URL if Config.FIREBASE_ENABLED else None
        )
        
        self.email_service = EmailService(
            smtp_server=Config.SMTP_SERVER,
            smtp_port=Config.SMTP_PORT,
            sender_email=Config.SENDER_EMAIL if Config.EMAIL_ENABLED else None,
            sender_password=Config.SENDER_PASSWORD if Config.EMAIL_ENABLED else None
        )
        
        self.tts_service = TTSService(
            enabled=Config.TTS_ENABLED,
            voice_id=Config.TTS_VOICE_ID,
            volume=Config.TTS_VOLUME
        )
        
        self._print_status()
    
    def _print_status(self) -> None:
        """Print initialization status"""
        logger.info(f"Known faces loaded: {self.face_engine.get_known_faces_count()}")
        logger.info(f"Today's attendance: {self.attendance_manager.get_present_count()} marked")
        logger.info(f"Firebase: {'Enabled' if self.firebase_service.is_enabled() else 'Disabled'}")
        logger.info(f"Email: {'Enabled' if self.email_service.is_enabled() else 'Disabled'}")
        logger.info(f"TTS: {'Enabled' if self.tts_service.is_enabled() else 'Disabled'}")
    
    def process_attendance(self, name: str) -> None:
        """
        Process attendance for recognized person
        
        Args:
            name: Name of the person
        """
        # Mark attendance locally
        if self.attendance_manager.mark_attendance(name):
            logger.info(f"✓ Attendance marked for {name}")
            
            # Post to Firebase
            if self.firebase_service.is_enabled():
                self.firebase_service.post_attendance(name)
            
            # Voice announcement
            if self.tts_service.is_enabled():
                self.tts_service.announce_attendance(name)
        else:
            logger.debug(f"Attendance already marked for {name}")
    
    def run(self) -> None:
        """Run the main application loop"""
        logger.info("Starting webcam...")
        
        # Initialize camera
        cap = cv2.VideoCapture(Config.CAMERA_INDEX)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, Config.CAMERA_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, Config.CAMERA_HEIGHT)
        
        if not cap.isOpened():
            logger.error("Failed to open camera")
            return
        
        logger.info("Camera started. Press 'q' to quit and send summary.")
        
        try:
            while True:
                success, frame = cap.read()
                
                if not success:
                    logger.warning("Failed to read frame")
                    continue
                
                # Recognize faces
                recognized_faces = self.face_engine.recognize_faces(
                    frame, 
                    scale=Config.FACE_RECOGNITION_SCALE
                )
                
                # Process attendance for recognized faces
                for name, _ in recognized_faces:
                    self.process_attendance(name)
                
                # Draw results on frame
                frame = self.face_engine.draw_recognition_results(frame, recognized_faces)
                
                # Display frame
                cv2.imshow('Daksha - Attendance System', frame)
                
                # Check for quit key
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    logger.info("Quit signal received")
                    break
                    
        except KeyboardInterrupt:
            logger.info("Application interrupted by user")
        
        finally:
            # Cleanup
            cap.release()
            cv2.destroyAllWindows()
            
            # Send email summary
            self._send_summary()
            
            logger.info("Application shutdown complete")
    
    def _send_summary(self) -> None:
        """Send attendance summary via email"""
        if not self.email_service.is_enabled():
            logger.info("Email service disabled. Skipping summary email.")
            return
        
        recipients = [email.strip() for email in Config.RECIPIENT_EMAILS if email.strip()]
        
        if not recipients:
            logger.warning("No recipient emails configured")
            return
        
        summary = self.attendance_manager.export_summary()
        logger.info(f"\\n{summary}")
        
        self.email_service.send_attendance_summary(recipients, summary)


def main():
    """Main entry point"""
    try:
        app = DakshaApp()
        app.run()
    except Exception as e:
        logger.exception(f"Fatal error: {e}")
        return 1
    return 0


if __name__ == "__main__":
    exit(main())
