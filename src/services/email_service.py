"""
Email Notification Service
Handles email notifications for attendance
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)


class EmailService:
    """Handles email notifications"""
    
    def __init__(self, smtp_server: str = 'smtp.gmail.com', 
                 smtp_port: int = 465,
                 sender_email: Optional[str] = None,
                 sender_password: Optional[str] = None):
        """
        Initialize email service
        
        Args:
            smtp_server: SMTP server address
            smtp_port: SMTP server port
            sender_email: Sender email address
            sender_password: Sender email password/app password
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.enabled = bool(sender_email and sender_password)
        
        if not self.enabled:
            logger.warning("Email service not configured. Email notifications disabled.")
    
    def send_attendance_summary(self, recipients: List[str], 
                               attendance_summary: str) -> bool:
        """
        Send attendance summary email
        
        Args:
            recipients: List of recipient email addresses
            attendance_summary: Formatted attendance summary text
            
        Returns:
            True if successful, False otherwise
        """
        if not self.enabled:
            logger.warning("Email service not enabled")
            return False
        
        try:
            # Create message
            message = MIMEMultipart()
            message['From'] = self.sender_email
            message['To'] = ', '.join(recipients)
            message['Subject'] = 'Attendance Summary - Daksha'
            
            # Add body
            body = f"""
Hello,

Here is today's attendance summary:

{attendance_summary}

---
This is an automated message from Daksha Attendance System.
            """
            message.attach(MIMEText(body, 'plain'))
            
            # Send email
            with smtplib.SMTP_SSL(self.smtp_server, self.smtp_port) as server:
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)
            
            logger.info(f"Attendance summary sent to {len(recipients)} recipients")
            return True
            
        except Exception as e:
            logger.error(f"Error sending email: {e}")
            return False
    
    def is_enabled(self) -> bool:
        """Check if email service is enabled"""
        return self.enabled
