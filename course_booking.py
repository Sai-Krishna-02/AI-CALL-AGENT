"""
Course Booking Manager
Handles course selection, demo date/time booking, and confirmation messages
"""

from knowledge_base import (
    find_course_in_text,
    find_day_in_text,
    find_time_in_text,
    COURSE_INFO
)

class CourseBookingManager:
    """Manages course booking workflow"""
    
    def __init__(self):
        self.courses = list(COURSE_INFO.keys())
        self.available_days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        self.available_times = ["10:00 AM", "2:00 PM", "4:00 PM"]
    
    def identify_course(self, user_input):
        """Identify Python or Java from spoken input"""
        course = find_course_in_text(user_input)
        if course:
            return course
        return None
    
    def identify_day(self, user_input):
        """Identify Monday-Friday from spoken input"""
        day = find_day_in_text(user_input)
        if day and day in self.available_days:
            return day
        return None
    
    def identify_time(self, user_input):
        """Identify available times (10 AM, 2 PM, 4 PM)"""
        time = find_time_in_text(user_input)
        if time and time in self.available_times:
            return time
        return None
    
    def get_course_info_text(self, course_name):
        """Generate course info message"""
        if course_name not in COURSE_INFO:
            return "I couldn't find that course. Please choose Python Full Stack or Java Full Stack."
        
        course = COURSE_INFO[course_name]
        info = (
            f"{course_name} course గురించి: "
            f"Duration: {course['duration']}, "
            f"Fee: {course['fee']}, "
            f"Average salary after course: {course['average_salary']}. "
            f"We cover Python, Django, Flask, REST APIs, React, and real projects. "
            f"Placement assistance available. "
        )
        return info
    
    def generate_course_confirmation(self, course_name):
        """Generate confirmation message for selected course"""
        if course_name == "Python Full Stack":
            return (
                "బాగుంది బ్రో! Python Full Stack course గెట్టీ! "
                "ఇది 8 weeks ఉంటుంది, fee 12,000 INR. "
                "Python, Django, Flask, React and real projects నేర్చుకుంటావు. "
                "Placement assistance కూడా ఉంటుంది. "
                "Demo class బుక్ చేద్దాం?"
            )
        elif course_name == "Java Full Stack":
            return (
                "నిస్, Java Full Stack బాగోయ్ బ్రో! "
                "ఇది 10 weeks ఉంటుంది, fee 14,000 INR. "
                "Java, Spring Boot, React, Microservices నేర్చుకుంటావు. "
                "Real-world projects and placement support ఉంటుంది. "
                "Demo book చేద్దాం?"
            )
        return f"Good choice, బ్రో! Let's book your {course_name} demo class."
    
    def generate_demo_booking_message(self):
        """Generate message to ask for demo booking"""
        return (
            "Perfect! Free demo class బుక్ చేద్దాం. "
            "ఏ రోజు suitable ఉంటుంది? Monday నుండి Friday, ఏదైనా. "
        )
    
    def generate_time_confirmation_message(self, time_slot):
        """Generate confirmation for selected time"""
        return (
            f"{time_slot} slot బాగుందా బ్రో? Perfect! "
            "Your name కనుక?"
        )
    
    def generate_day_confirmation_message(self, day):
        """Generate confirmation for selected day"""
        return f"Great! {day} కు book చేద్దాం. ఏ టైమ్ convenient? 10 AM, 2 PM, లేదా 4 PM?"
    
    def generate_booking_confirmation(self, student_name, course_name, day, time):
        """Generate final booking confirmation message"""
        confirmation = (
            f"Perfect బ్రో! Your demo class confirmed. "
            f"Student: {student_name}, "
            f"Course: {course_name}, "
            f"Date: {day}, "
            f"Time: {time}. "
            f"We'll send you a reminder SMS. "
        )
        return confirmation
    
    def generate_closing_message(self):
        """Generate closing message for the call"""
        return (
            "Thank you చాలా బ్రో! నిన్ను demo class లో చూసుకుంటాం. "
            "ఉండుకోండి excited! "
            "Ten Thousand Coders - మీ success journey ఇక్కడ నుండి ఆరంభం! "
            "Bye బ్రో!"
        )
    
    def is_rejection_response(self, user_input):
        """Check if user is rejecting the offer"""
        text_lower = user_input.lower()
        rejection_words = [
            "not interested",
            "no",
            "nope",
            "not now",
            "later",
            "maybe",
            "don't want",
            "not for me",
            "not interested",
            "no thanks",
            "stop",
            "stop calling",
            "remove my number",
            "don't call me"
        ]
        
        for word in rejection_words:
            if word in text_lower:
                return True
        return False
    
    def is_strong_rejection(self, user_input):
        """Check if user is strongly rejecting further contact"""
        text_lower = user_input.lower()
        strong_rejection = [
            "stop calling",
            "don't call me",
            "remove my number",
            "stop calling me",
            "do not call",
            "don't call again"
        ]
        
        for phrase in strong_rejection:
            if phrase in text_lower:
                return True
        return False
    
    def generate_rejection_message(self):
        """Generate respectful rejection message"""
        return (
            "No problem బ్రో! We respect your decision. "
            "ఇందుకు ఏ సమయం అయితే, మీకు reach out చేస్తాం. "
            "Thank you!"
        )
    
    def validate_phone_number(self, phone):
        """Validate phone number format"""
        # Remove spaces and hyphens
        phone = phone.replace(" ", "").replace("-", "")
        
        # Check if it starts with + and has country code
        if phone.startswith("+"):
            # Remove the + and check if remaining is digits
            phone_digits = phone[1:]
            return phone_digits.isdigit() and len(phone_digits) >= 10
        
        return False
