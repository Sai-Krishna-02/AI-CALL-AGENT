"""
Sales Intelligence Module
Manages the overall conversation flow and state for the sales agent
"""

import logging
from course_booking import CourseBookingManager
from question_answerer import QuestionAnswerer

logger = logging.getLogger(__name__)

class SalesIntelligence:
    """Manages sales conversation flow"""
    
    # Conversation stages
    STAGE_INTRODUCTION = 0
    STAGE_INTEREST_CHECK = 1
    STAGE_COURSE_SELECTION = 2
    STAGE_COURSE_INFO = 3
    STAGE_Q_AND_A = 4
    STAGE_DEMO_OFFER = 5
    STAGE_DAY_SELECTION = 6
    STAGE_TIME_SELECTION = 7
    STAGE_NAME_COLLECTION = 8
    STAGE_CONFIRMATION = 9
    STAGE_CLOSING = 10
    STAGE_REJECTED = 11
    
    def __init__(self, question_answerer=None):
        """Initialize sales intelligence"""
        self.booking_manager = CourseBookingManager()
        self.question_answerer = question_answerer or QuestionAnswerer()
        self.reset_state()
    
    def reset_state(self):
        """Reset conversation state"""
        self.stage = self.STAGE_INTRODUCTION
        self.turn_count = 0
        self.selected_course = None
        self.selected_day = None
        self.selected_time = None
        self.student_name = None
        self.student_phone = None
        self.conversation_history = []
        self.demo_offered = False
        self.last_ai_response = ""
    
    def get_introduction_message(self):
        """Generate introduction message"""
        return (
            "Hello బ్రో! నేను Ajay, Ten Thousand Coders నుండి. "
            "Full Stack programming courses గురించి మాట్లాడటానికి calling. "
            "Software development నేర్చుకోవడానికి interested ఉన్నావా బ్రో?"
        )
    
    def process_user_input(self, user_input, phone_number=None):
        """
        Process user input and return appropriate response
        Main entry point for handling user speech
        """
        self.turn_count += 1
        self.conversation_history.append({"user": user_input, "stage": self.stage})
        
        if not user_input or user_input.strip() == "":
            return self.handle_empty_input()
        
        user_input_lower = user_input.lower().strip()
        
        # Check for hard rejections first
        if self.booking_manager.is_strong_rejection(user_input):
            self.stage = self.STAGE_REJECTED
            response = (
                "Understood బ్రో. We respect your choice. "
                "Thank you for your time!"
            )
            return response
        
        # Handle based on conversation stage
        if self.stage == self.STAGE_INTRODUCTION:
            return self.handle_introduction(user_input)
        
        elif self.stage == self.STAGE_INTEREST_CHECK:
            return self.handle_interest_check(user_input)
        
        elif self.stage == self.STAGE_COURSE_SELECTION:
            return self.handle_course_selection(user_input)
        
        elif self.stage == self.STAGE_COURSE_INFO:
            return self.handle_course_info(user_input)
        
        elif self.stage == self.STAGE_Q_AND_A:
            return self.handle_qa(user_input)
        
        elif self.stage == self.STAGE_DEMO_OFFER:
            return self.handle_demo_offer(user_input)
        
        elif self.stage == self.STAGE_DAY_SELECTION:
            return self.handle_day_selection(user_input)
        
        elif self.stage == self.STAGE_TIME_SELECTION:
            return self.handle_time_selection(user_input)
        
        elif self.stage == self.STAGE_NAME_COLLECTION:
            return self.handle_name_collection(user_input)
        
        elif self.stage == self.STAGE_CONFIRMATION:
            return self.handle_confirmation(user_input)
        
        elif self.stage == self.STAGE_CLOSING:
            return self.booking_manager.generate_closing_message()
        
        elif self.stage == self.STAGE_REJECTED:
            return "Thank you for considering us. Bye!"
        
        return "Sorry, I couldn't understand. Can you repeat?"
    
    def handle_empty_input(self):
        """Handle empty or silent input"""
        if self.stage == self.STAGE_INTRODUCTION:
            return self.get_introduction_message()
        elif self.stage == self.STAGE_INTEREST_CHECK:
            return "Are you interested in learning Full Stack development?"
        elif self.stage == self.STAGE_DEMO_OFFER:
            return "Would you like to book a free demo class?"
        else:
            return "Sorry, I didn't hear anything. Can you say that again?"
    
    def handle_introduction(self, user_input):
        """Handle introduction stage"""
        self.stage = self.STAGE_INTEREST_CHECK
        return (
            "Great నేలక! I'm excited to tell you about our courses. "
            "Are you interested in Full Stack development, బ్రో?"
        )
    
    def handle_interest_check(self, user_input):
        """Handle interest check stage"""
        user_lower = user_input.lower()
        
        # Check if interested
        positive_indicators = ["yes", "yeah", "sure", "interested", "definitely", "tell me", "yes please"]
        negative_indicators = ["no", "not interested", "nope", "stop", "remove"]
        
        if any(word in user_lower for word in negative_indicators):
            self.stage = self.STAGE_REJECTED
            return self.booking_manager.generate_rejection_message()
        
        if any(word in user_lower for word in positive_indicators):
            self.stage = self.STAGE_COURSE_SELECTION
            return (
                "Perfect బ్రో! We offer two main programs: "
                "Python Full Stack - 8 weeks, 12,000 rupees, "
                "or Java Full Stack - 10 weeks, 14,000 rupees. "
                "Which one interests you?"
            )
        
        # Unclear response, ask again
        return "Can you tell me if you're interested in learning Full Stack development?"
    
    def handle_course_selection(self, user_input):
        """Handle course selection stage"""
        course = self.booking_manager.identify_course(user_input)
        
        if course:
            self.selected_course = course
            self.stage = self.STAGE_COURSE_INFO
            return self.booking_manager.generate_course_confirmation(course)
        
        # User is asking questions instead
        if self.question_answerer.is_question(user_input):
            response = self.question_answerer.answer_question(user_input)
            return response
        
        return (
            "Please tell me which course interests you: "
            "Python Full Stack or Java Full Stack?"
        )
    
    def handle_course_info(self, user_input):
        """Handle course info and Q&A stage"""
        user_lower = user_input.lower()
        
        # Check if asking for demo
        if any(word in user_lower for word in ["yes", "sure", "ready", "let's", "go ahead", "book"]):
            self.stage = self.STAGE_DEMO_OFFER
            self.demo_offered = True
            return self.booking_manager.generate_demo_booking_message()
        
        # Check for more information requests
        if self.question_answerer.is_question(user_input):
            self.stage = self.STAGE_Q_AND_A
            response = self.question_answerer.answer_question(user_input, self.selected_course)
            return response + " Any other questions?"
        
        # Unclear, suggest moving forward
        return (
            f"Does {self.selected_course} interest you బ్రో? "
            "Would you like to book a free demo class to learn more?"
        )
    
    def handle_qa(self, user_input):
        """Handle Q&A stage"""
        user_lower = user_input.lower()
        
        # Check if ready for demo
        if any(word in user_lower for word in ["yes", "ready", "let's book", "let's demo", "sure"]):
            self.stage = self.STAGE_DEMO_OFFER
            self.demo_offered = True
            return self.booking_manager.generate_demo_booking_message()
        
        # Check if asking more questions
        if self.question_answerer.is_question(user_input):
            response = self.question_answerer.answer_question(user_input, self.selected_course)
            return response + " More questions?"
        
        # No clear intent, ask about demo
        return (
            f"I hope that helped! Let's book a free demo for {self.selected_course}. "
            "What day suits you best, బ్రో?"
        )
    
    def handle_demo_offer(self, user_input):
        """Handle demo offer stage"""
        user_lower = user_input.lower()
        
        # Check for strong rejection
        if self.booking_manager.is_rejection_response(user_input):
            self.stage = self.STAGE_REJECTED
            return self.booking_manager.generate_rejection_message()
        
        # Check if they want to proceed
        if any(word in user_lower for word in ["yes", "sure", "okay", "ok", "let's", "ready"]):
            self.stage = self.STAGE_DAY_SELECTION
            return (
                "Perfect! When do you want to attend? "
                "Monday, Tuesday, Wednesday, Thursday, or Friday?"
            )
        
        # Unclear
        return "Would you like to book a free demo class, బ్రో?"
    
    def handle_day_selection(self, user_input):
        """Handle day selection stage"""
        day = self.booking_manager.identify_day(user_input)
        
        if day:
            self.selected_day = day
            self.stage = self.STAGE_TIME_SELECTION
            return self.booking_manager.generate_day_confirmation_message(day)
        
        return (
            "Please choose a day from Monday to Friday. "
            "Which day is convenient?"
        )
    
    def handle_time_selection(self, user_input):
        """Handle time selection stage"""
        time = self.booking_manager.identify_time(user_input)
        
        if time:
            self.selected_time = time
            self.stage = self.STAGE_NAME_COLLECTION
            return self.booking_manager.generate_time_confirmation_message(time)
        
        return (
            "Which time slot works best? "
            "10 AM, 2 PM, or 4 PM?"
        )
    
    def handle_name_collection(self, user_input):
        """Handle name collection stage"""
        # Simple name extraction - take the input as name
        name = user_input.strip()
        
        if len(name) >= 2 and not self.question_answerer.is_question(user_input):
            self.student_name = name
            self.stage = self.STAGE_CONFIRMATION
            return (
                f"Thank you {name}! "
                f"Let me confirm: {self.selected_course} demo on {self.selected_day} at {self.selected_time}. "
                "Your phone number was used for this booking. All correct, బ్రో?"
            )
        
        return "Please tell me your full name."
    
    def handle_confirmation(self, user_input):
        """Handle confirmation stage"""
        user_lower = user_input.lower()
        
        # Check if confirmed
        if any(word in user_lower for word in ["yes", "correct", "sure", "okay", "ok", "confirm"]):
            self.stage = self.STAGE_CLOSING
            confirmation = self.booking_manager.generate_booking_confirmation(
                self.student_name,
                self.selected_course,
                self.selected_day,
                self.selected_time
            )
            return confirmation + " " + self.booking_manager.generate_closing_message()
        
        # Allow correction
        if any(word in user_lower for word in ["no", "wait", "change", "different"]):
            return "What needs to be changed? Tell me."
        
        return (
            f"Confirm please: {self.selected_course} on {self.selected_day} "
            f"at {self.selected_time}?"
        )
    
    def get_state_dict(self):
        """Return current state for persistence"""
        return {
            "stage": self.stage,
            "turn_count": self.turn_count,
            "selected_course": self.selected_course,
            "selected_day": self.selected_day,
            "selected_time": self.selected_time,
            "student_name": self.student_name,
            "student_phone": self.student_phone,
            "demo_offered": self.demo_offered,
            "conversation_history": self.conversation_history
        }
    
    def restore_state(self, state_dict):
        """Restore state from dictionary"""
        self.stage = state_dict.get("stage", self.STAGE_INTRODUCTION)
        self.turn_count = state_dict.get("turn_count", 0)
        self.selected_course = state_dict.get("selected_course")
        self.selected_day = state_dict.get("selected_day")
        self.selected_time = state_dict.get("selected_time")
        self.student_name = state_dict.get("student_name")
        self.student_phone = state_dict.get("student_phone")
        self.demo_offered = state_dict.get("demo_offered", False)
        self.conversation_history = state_dict.get("conversation_history", [])
    
    def should_end_call(self):
        """Check if call should end"""
        return self.stage == self.STAGE_CLOSING or self.stage == self.STAGE_REJECTED
    
    def can_create_booking(self):
        """Check if we have enough info to create booking"""
        return (
            self.selected_course and
            self.selected_day and
            self.selected_time and
            self.student_name
        )
