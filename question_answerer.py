"""
Question Answerer
Handles question identification and routing to knowledge base or Gemini
"""

import os
import logging
from knowledge_base import FAQS, get_faq_answer, COURSE_INFO

logger = logging.getLogger(__name__)

class QuestionAnswerer:
    """Answers questions from knowledge base or uses Gemini for complex queries"""
    
    QUESTION_KEYWORDS = {
        "course_details": ["course", "curriculum", "what do you teach", "what's taught", "topics"],
        "fees": ["cost", "fee", "price", "how much", "expense", "charges"],
        "placement": ["placement", "job", "get placed", "jobs after", "hired"],
        "salary": ["salary", "package", "earn", "income", "how much will i earn"],
        "internship": ["internship", "intern", "work experience"],
        "certificate": ["certificate", "certificate after", "certified"],
        "refund": ["refund", "money back", "guarantee"],
        "batch_size": ["batch", "how many students", "class size"],
        "timing": ["timing", "schedule", "when", "weekends", "duration"],
        "projects": ["projects", "build", "real projects", "portfolio"],
        "mentor": ["mentor", "support", "help", "guidance"],
        "who_are_you": ["who are you", "what are you", "who am i talking to"],
        "what_can_you_do": ["what can you do", "how can you help", "what can i do"],
        "ai_general": ["ai", "artificial intelligence", "llm", "how does ai work", "what is ai"],
        "full_stack": ["full stack", "frontend", "backend", "what is full stack"],
        "python_why": ["why python", "why should i learn python"],
        "eligibility": ["eligibility", "requirements", "do i need", "prerequisite", "prior knowledge"],
        "part_time": ["part time", "flexible", "can i work while", "balance"],
        "post_course": ["after course", "after completion", "what after", "support after"]
    }
    
    def __init__(self, gemini_client=None):
        """Initialize with optional Gemini client"""
        self.gemini_client = gemini_client
    
    def identify_question_type(self, user_input):
        """Identify the type of question asked"""
        text_lower = user_input.lower()
        
        for question_type, keywords in self.QUESTION_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text_lower:
                    return question_type
        
        return None
    
    def is_question(self, user_input):
        """Check if user input is a question"""
        text_lower = user_input.strip().lower()
        question_indicators = ["?", "how", "what", "why", "when", "where", "who", "can i", "do you"]
        
        for indicator in question_indicators:
            if indicator in text_lower:
                return True
        
        return False
    
    def answer_from_knowledge_base(self, question):
        """Try to answer from FAQ first"""
        answer = get_faq_answer(question)
        return answer
    
    def get_course_specific_answer(self, question_type, course_name=None):
        """Get course-specific answer if applicable"""
        if not course_name or course_name not in COURSE_INFO:
            return None
        
        course = COURSE_INFO[course_name]
        
        if question_type == "course_details":
            return (
                f"{course_name} covers: {', '.join(course['topics'])}. "
                f"Duration: {course['duration']}. "
                f"You'll build real projects like {', '.join(course['projects'][:2])}."
            )
        
        elif question_type == "fees":
            return f"{course_name} costs {course['fee']} for {course['duration']}. Value for money!"
        
        elif question_type == "placement":
            return (
                f"Yes, we provide {course_name} graduates with placement assistance. "
                f"Average salary: {course['average_salary']}. "
                "Success depends on your effort and interview preparation."
            )
        
        elif question_type == "salary":
            return f"{course_name} graduates typically earn {course['average_salary']} after placement."
        
        elif question_type == "internship":
            return f"Yes, internship opportunities available during and after {course_name}."
        
        elif question_type == "certificate":
            return f"Yes, you'll get a {course_name} completion certificate."
        
        elif question_type == "refund":
            return f"{course_name}: {course['refund_policy']}"
        
        elif question_type == "batch_size":
            return f"{course_name} batches have {course['batch_size']}."
        
        elif question_type == "timing":
            return f"{course_name} is {course['duration']} intensive, but flexible learning available."
        
        elif question_type == "projects":
            projects = ', '.join(course['projects'])
            return f"In {course_name}, you'll build: {projects}. All real, production-ready projects."
        
        elif question_type == "mentor":
            return f"{course_name} includes {course['duration']} live mentoring with experienced mentors."
        
        return None
    
    def answer_general_question(self, question):
        """Answer general knowledge questions"""
        question_lower = question.lower()
        
        if any(word in question_lower for word in ["who are you", "who am i talking to", "your name"]):
            return (
                "I'm an AI sales assistant from Ten Thousand Coders. "
                "I'm here to help you learn about our Full Stack programming courses."
            )
        
        if any(word in question_lower for word in ["what can you do", "how can you help"]):
            return (
                "I can answer questions about our Python and Java Full Stack courses, "
                "explain the curriculum, discuss fees and placement, and help you book a free demo."
            )
        
        if any(word in question_lower for word in ["what is ai", "artificial intelligence"]):
            return (
                "AI (Artificial Intelligence) means computer systems that can think and learn. "
                "They understand language, make decisions, and improve from experience."
            )
        
        if any(word in question_lower for word in ["what is llm", "large language model"]):
            return (
                "LLM stands for Large Language Model. "
                "It's an AI trained on massive text data to understand and generate human language. "
                "I'm an LLM helping you today!"
            )
        
        if any(word in question_lower for word in ["how does ai work"]):
            return (
                "AI learns from data using neural networks inspired by the brain. "
                "It finds patterns in data and uses them to make predictions or decisions."
            )
        
        if any(word in question_lower for word in ["full stack"]):
            return (
                "Full stack development means learning both frontend (user interface) and backend (server). "
                "You build complete applications from UI to database."
            )
        
        if any(word in question_lower for word in ["why python", "why should i learn python"]):
            return (
                "Python is beginner-friendly, has huge demand in tech jobs, "
                "and is used in web development, data science, and AI. "
                "It's perfect for starting full stack development."
            )
        
        return None
    
    def answer_question(self, question, course_name=None, use_gemini=True):
        """
        Main method to answer any question
        First checks FAQ, then course-specific, then Gemini
        """
        try:
            # 1. Try FAQ/Knowledge Base first
            kb_answer = self.answer_from_knowledge_base(question)
            if kb_answer:
                return kb_answer
            
            # 2. Try course-specific answer if course selected
            question_type = self.identify_question_type(question)
            if question_type and course_name:
                course_answer = self.get_course_specific_answer(question_type, course_name)
                if course_answer:
                    return course_answer
            
            # 3. Try general knowledge question
            general_answer = self.answer_general_question(question)
            if general_answer:
                return general_answer
            
            # 4. Use Gemini if available
            if use_gemini and self.gemini_client:
                try:
                    gemini_answer = self.answer_with_gemini(question, course_name)
                    if gemini_answer:
                        return gemini_answer
                except Exception as e:
                    logger.error(f"Gemini error: {e}")
            
            # 5. Fallback response
            return (
                "I don't have specific information about that right now. "
                "Let me connect you with our team, or feel free to ask me about our courses directly."
            )
        
        except Exception as e:
            logger.error(f"Error in answer_question: {e}")
            return "Let me help you with that. Can you tell me more about what you'd like to know?"
    
    def answer_with_gemini(self, question, course_name=None):
        """Use Gemini for complex questions"""
        if not self.gemini_client:
            return None
        
        try:
            # Build context from knowledge base
            knowledge_context = (
                "You are an AI sales assistant for Ten Thousand Coders, "
                "a Full Stack programming course provider. "
                "Always answer based on the following course information only:\n\n"
            )
            
            for course, info in COURSE_INFO.items():
                knowledge_context += (
                    f"{course}: {info['duration']}, ₹{info['fee']}, "
                    f"Topics: {', '.join(info['topics'])}. "
                    f"Average salary: {info['average_salary']}. "
                )
            
            knowledge_context += (
                "\nRules: "
                "1. Only answer about our courses or general AI/tech questions. "
                "2. Never invent fees, salaries, or guarantees. "
                "3. Keep answers concise for phone conversations. "
                "4. Be helpful but honest. "
                "5. If you don't know, say so and offer to connect with our team. "
            )
            
            if course_name:
                knowledge_context += f"\nStudent is interested in {course_name}."
            
            # Call Gemini
            prompt = f"{knowledge_context}\n\nStudent asks: {question}\n\nAnswer briefly:"
            
            response = self.gemini_client.generate_content(prompt)
            
            if response and response.text:
                # Ensure response is concise
                text = response.text.strip()
                if len(text) > 500:
                    text = text[:500] + "..."
                return text
        
        except Exception as e:
            logger.error(f"Gemini error: {e}")
        
        return None
    
    def handle_no_understanding(self):
        """Handle case where agent doesn't understand input"""
        return (
            "Sorry, I didn't quite catch that. "
            "Are you interested in our Python Full Stack or Java Full Stack courses? "
            "Or do you have any questions?"
        )
