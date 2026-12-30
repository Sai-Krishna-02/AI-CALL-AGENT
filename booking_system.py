"""
Booking System
Manages JSON file storage for student bookings
"""

import json
import logging
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)

class BookingSystem:
    """Manages student bookings with JSON storage"""
    
    BOOKINGS_FILE = "student_bookings.json"
    
    def __init__(self, bookings_file=None):
        """Initialize booking system with optional custom file path"""
        self.bookings_file = bookings_file or self.BOOKINGS_FILE
        self.ensure_file_exists()
    
    def ensure_file_exists(self):
        """Ensure bookings file exists, create if not"""
        try:
            if not Path(self.bookings_file).exists():
                self.save_bookings([])
                logger.info(f"Created new bookings file: {self.bookings_file}")
        except Exception as e:
            logger.error(f"Error ensuring bookings file exists: {e}")
    
    def load_bookings(self):
        """Load all bookings from JSON file"""
        try:
            with open(self.bookings_file, 'r', encoding='utf-8') as f:
                content = f.read()
                if not content:
                    return []
                bookings = json.loads(content)
                return bookings if isinstance(bookings, list) else []
        except FileNotFoundError:
            logger.warning(f"Bookings file not found: {self.bookings_file}")
            return []
        except json.JSONDecodeError as e:
            logger.error(f"Error decoding bookings JSON: {e}")
            return []
        except Exception as e:
            logger.error(f"Error loading bookings: {e}")
            return []
    
    def save_bookings(self, bookings):
        """Save bookings to JSON file"""
        try:
            with open(self.bookings_file, 'w', encoding='utf-8') as f:
                json.dump(bookings, f, ensure_ascii=False, indent=2)
            logger.info(f"Saved {len(bookings)} bookings to {self.bookings_file}")
            return True
        except Exception as e:
            logger.error(f"Error saving bookings: {e}")
            return False
    
    def create_booking(self, student_name, student_phone, course_name, demo_date, demo_time):
        """Create a new booking"""
        try:
            booking = {
                "student_name": student_name,
                "student_phone": student_phone,
                "course_name": course_name,
                "demo_date": demo_date,
                "demo_time": demo_time,
                "booking_date": datetime.now().strftime("%Y-%m-%d"),
                "booking_time": datetime.now().strftime("%H:%M:%S"),
                "booking_status": "confirmed",
                "id": self.generate_booking_id()
            }
            return booking
        except Exception as e:
            logger.error(f"Error creating booking: {e}")
            return None
    
    def save_booking(self, booking):
        """Save a single booking to the JSON file"""
        if not booking:
            return False
        
        try:
            bookings = self.load_bookings()
            bookings.append(booking)
            return self.save_bookings(bookings)
        except Exception as e:
            logger.error(f"Error saving booking: {e}")
            return False
    
    def get_bookings_for_date(self, date_str):
        """Get all bookings for a specific date"""
        try:
            bookings = self.load_bookings()
            return [b for b in bookings if b.get("demo_date") == date_str]
        except Exception as e:
            logger.error(f"Error getting bookings for date: {e}")
            return []
    
    def get_student_booking(self, student_phone):
        """Get booking(s) by student phone number"""
        try:
            bookings = self.load_bookings()
            return [b for b in bookings if b.get("student_phone") == student_phone]
        except Exception as e:
            logger.error(f"Error getting student booking: {e}")
            return []
    
    def get_course_info(self, course_name):
        """Get info about a course"""
        # This imports from knowledge_base
        try:
            from knowledge_base import COURSE_INFO
            return COURSE_INFO.get(course_name)
        except Exception as e:
            logger.error(f"Error getting course info: {e}")
            return None
    
    def validate_booking(self, booking):
        """Validate booking data"""
        required_fields = [
            "student_name",
            "student_phone",
            "course_name",
            "demo_date",
            "demo_time"
        ]
        
        for field in required_fields:
            if not booking.get(field):
                logger.warning(f"Missing required field in booking: {field}")
                return False
        
        return True
    
    def generate_booking_id(self):
        """Generate unique booking ID"""
        import uuid
        return str(uuid.uuid4())[:8]
    
    def get_all_bookings(self):
        """Get all bookings"""
        return self.load_bookings()
    
    def update_booking_status(self, booking_id, status):
        """Update booking status"""
        try:
            bookings = self.load_bookings()
            for booking in bookings:
                if booking.get("id") == booking_id:
                    booking["booking_status"] = status
                    break
            return self.save_bookings(bookings)
        except Exception as e:
            logger.error(f"Error updating booking status: {e}")
            return False
    
    def delete_booking(self, booking_id):
        """Delete a booking by ID"""
        try:
            bookings = self.load_bookings()
            bookings = [b for b in bookings if b.get("id") != booking_id]
            return self.save_bookings(bookings)
        except Exception as e:
            logger.error(f"Error deleting booking: {e}")
            return False
    
    def get_booking_stats(self):
        """Get statistics about bookings"""
        try:
            bookings = self.load_bookings()
            if not bookings:
                return {"total": 0, "by_course": {}, "by_status": {}}
            
            stats = {
                "total": len(bookings),
                "by_course": {},
                "by_status": {}
            }
            
            for booking in bookings:
                course = booking.get("course_name", "Unknown")
                status = booking.get("booking_status", "unknown")
                
                stats["by_course"][course] = stats["by_course"].get(course, 0) + 1
                stats["by_status"][status] = stats["by_status"].get(status, 0) + 1
            
            return stats
        except Exception as e:
            logger.error(f"Error getting booking stats: {e}")
            return {"total": 0}
