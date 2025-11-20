"""
Attendance Manager
Handles attendance recording and tracking
"""

import csv
from datetime import datetime, date
from pathlib import Path
from typing import Set, List, Dict
import logging

logger = logging.getLogger(__name__)


class AttendanceManager:
    """Manages attendance recording and tracking"""
    
    def __init__(self, attendance_dir: str):
        """
        Initialize attendance manager
        
        Args:
            attendance_dir: Directory to store attendance records
        """
        self.attendance_dir = Path(attendance_dir)
        self.attendance_dir.mkdir(parents=True, exist_ok=True)
        self.marked_today: Set[str] = set()
        self.attendance_records: List[Dict[str, str]] = []
        self._load_today_attendance()
    
    def _get_today_filename(self) -> Path:
        """Get the filename for today's attendance"""
        today = date.today()
        filename = f"attendance_{today.strftime('%Y_%m_%d')}.csv"
        return self.attendance_dir / filename
    
    def _load_today_attendance(self) -> None:
        """Load already marked attendance for today"""
        filename = self._get_today_filename()
        
        if filename.exists():
            try:
                with open(filename, 'r', newline='') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        self.marked_today.add(row['Name'])
                        self.attendance_records.append(row)
                logger.info(f"Loaded {len(self.marked_today)} attendance records for today")
            except Exception as e:
                logger.error(f"Error loading today's attendance: {e}")
        else:
            # Create new file with headers
            self._initialize_attendance_file(filename)
    
    def _initialize_attendance_file(self, filename: Path) -> None:
        """Initialize a new attendance file with headers"""
        try:
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Name', 'Date', 'Time', 'Hour'])
            logger.info(f"Created new attendance file: {filename}")
        except Exception as e:
            logger.error(f"Error creating attendance file: {e}")
    
    def mark_attendance(self, name: str) -> bool:
        """
        Mark attendance for a person
        
        Args:
            name: Name of the person
            
        Returns:
            True if attendance was marked, False if already marked
        """
        if name in self.marked_today:
            return False
        
        now = datetime.now()
        today = date.today()
        
        attendance_record = {
            'Name': name,
            'Date': today.strftime('%Y-%m-%d'),
            'Time': now.strftime('%H:%M:%S'),
            'Hour': now.strftime('%H')
        }
        
        # Write to file
        filename = self._get_today_filename()
        try:
            with open(filename, 'a', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['Name', 'Date', 'Time', 'Hour'])
                writer.writerow(attendance_record)
            
            # Update internal tracking
            self.marked_today.add(name)
            self.attendance_records.append(attendance_record)
            
            logger.info(f"Marked attendance for {name} at {attendance_record['Time']}")
            return True
            
        except Exception as e:
            logger.error(f"Error marking attendance for {name}: {e}")
            return False
    
    def is_marked_today(self, name: str) -> bool:
        """Check if attendance is already marked for a person today"""
        return name in self.marked_today
    
    def get_today_attendance(self) -> List[Dict[str, str]]:
        """Get all attendance records for today"""
        return self.attendance_records.copy()
    
    def get_present_count(self) -> int:
        """Get count of people present today"""
        return len(self.marked_today)
    
    def get_present_list(self) -> List[str]:
        """Get list of names present today"""
        return sorted(list(self.marked_today))
    
    def export_summary(self) -> str:
        """Export today's attendance as a formatted string"""
        today = date.today()
        date_str = today.strftime("%B %d, %Y")
        present_list = self.get_present_list()
        
        summary = f"Attendance for {date_str}\\n"
        summary += f"Total Present: {len(present_list)}\\n"
        summary += f"Present: {', '.join(present_list)}"
        
        return summary
