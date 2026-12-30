"""
Knowledge Base for AI Sales Agent
Contains course information and FAQs
"""

COURSE_INFO = {
    "Python Full Stack": {
        "duration": "8 weeks",
        "fee": "12,000 INR",
        "discounted_fee": "12,000 INR",
        "topics": [
            "Python",
            "Django",
            "Flask",
            "REST APIs",
            "SQL/databases",
            "React",
            "Git",
            "Deployment basics"
        ],
        "projects": [
            "E-commerce",
            "Social media application",
            "Chat application",
            "Portfolio",
            "API projects"
        ],
        "placement_assistance": True,
        "average_salary": "5-8 LPA",
        "internships": True,
        "certificates": True,
        "mentors": True,
        "batch_size": "20-30 students",
        "demo_available": True,
        "refund_policy": "30-day money-back guarantee",
        "eligibility": "Basic programming knowledge",
        "post_course_support": "Lifetime access to course materials"
    },
    "Java Full Stack": {
        "duration": "10 weeks",
        "fee": "14,000 INR",
        "discounted_fee": "14,000 INR",
        "topics": [
            "Java",
            "Spring Boot",
            "React",
            "Databases",
            "Microservices"
        ],
        "projects": [
            "E-commerce",
            "Microservices application",
            "REST APIs",
            "Real-time projects"
        ],
        "placement_assistance": True,
        "average_salary": "6-9 LPA",
        "internships": True,
        "certificates": True,
        "mentors": True,
        "batch_size": "20-30 students",
        "demo_available": True,
        "refund_policy": "30-day money-back guarantee",
        "eligibility": "Basic programming knowledge",
        "post_course_support": "Lifetime access to course materials"
    }
}

FAQS = {
    "What is full stack development?": (
        "Full stack development means learning both frontend and backend technologies. "
        "You'll build complete web applications from the user interface to the server and database."
    ),
    "Why Python?": (
        "Python is beginner-friendly, has huge demand in the job market, and is used in web development, "
        "data science, and AI. It's the perfect starting language for full stack development."
    ),
    "Is placement guaranteed?": (
        "We provide placement assistance and connect you with hiring partners. "
        "Success depends on your effort, project quality, and interview preparation."
    ),
    "How much does the course cost?": (
        "Python Full Stack is 12,000 INR for 8 weeks. Java Full Stack is 14,000 INR for 10 weeks. "
        "Both include live mentoring, real projects, and lifetime access."
    ),
    "Do I need Python knowledge?": (
        "No, our courses are beginner-friendly. We start from the basics and progress step by step. "
        "Basic programming logic is helpful but not required."
    ),
    "How many students are in a batch?": (
        "We keep batch sizes small - between 20-30 students per batch. "
        "This ensures personalized attention from mentors."
    ),
    "What happens after the course?": (
        "After completion, you get a certificate, lifetime access to materials, and placement assistance. "
        "We also provide post-course support and help with interview preparation."
    ),
    "Are projects real?": (
        "Yes, absolutely! You'll build real, production-quality projects like e-commerce platforms, "
        "social media apps, and chat applications. These projects go into your portfolio."
    ),
    "Is there an internship?": (
        "Yes, internship opportunities are available for selected students during and after the course. "
        "It's a great way to gain real-world experience."
    ),
    "Is there a refund?": (
        "Yes, we offer a 30-day money-back guarantee. If you're not satisfied within 30 days, "
        "we'll refund your full payment, no questions asked."
    ),
    "What salary can I expect?": (
        "Python Full Stack graduates typically earn 5-8 LPA (Lakhs Per Annum) initially. "
        "Java Full Stack graduates earn 6-9 LPA. Salary depends on your skills, experience, and market demand."
    ),
    "Is 8 weeks enough?": (
        "Our 8-week Python Full Stack course is intensive but comprehensive. "
        "Combined with self-study and projects, it's enough to build job-ready skills. "
        "Many of our students get placed within 2-3 months after completion."
    ),
    "Who are you?": (
        "I'm an AI sales assistant from Ten Thousand Coders. I'm here to help you learn about our "
        "Full Stack programming courses and book a free demo class."
    ),
    "What can you do?": (
        "I can answer questions about our Python and Java Full Stack courses, explain course content, "
        "discuss fees and placement assistance, and help you book a free demo class."
    ),
    "What is AI?": (
        "AI or Artificial Intelligence means computers that can think and learn like humans. "
        "They can understand language, make decisions, and improve over time."
    ),
    "What is an LLM?": (
        "LLM stands for Large Language Model. It's an AI system trained on massive amounts of text data "
        "to understand and generate human language. I'm an LLM helping you today."
    ),
    "How does AI work?": (
        "AI learns from data using neural networks - systems inspired by the human brain. "
        "It finds patterns in data and uses them to make predictions or decisions."
    ),
    "Do I need prior coding experience?": (
        "No, our courses are designed for absolute beginners. We teach step by step from the fundamentals."
    ),
    "Can I learn part-time?": (
        "The courses are intensive, but we offer flexible learning options. "
        "Many students balance it with work or other commitments. Let's discuss timing in the demo class."
    ),
    "What's included in the course?": (
        "Each course includes live classes with mentors, real-world projects, code reviews, "
        "placement assistance, certificates, and lifetime access to course materials."
    )
}

# Course-specific keywords for matching user input
PYTHON_KEYWORDS = ["python", "python full stack", "full stack python", "django", "flask", "react"]
JAVA_KEYWORDS = ["java", "java full stack", "full stack java", "spring", "spring boot", "microservices"]

DAYS_OF_WEEK = ["monday", "tuesday", "wednesday", "thursday", "friday"]

AVAILABLE_TIMES = {
    "10:00 AM": ["10", "10 am", "morning", "10am", "10:00"],
    "2:00 PM": ["2", "2 pm", "afternoon", "2pm", "2:00", "14:00"],
    "4:00 PM": ["4", "4 pm", "evening", "4pm", "4:00", "16:00"]
}

def get_course_by_name(course_name):
    """Get course info by name (case-insensitive)"""
    for course in COURSE_INFO:
        if course.lower() == course_name.lower():
            return COURSE_INFO[course]
    return None

def find_course_in_text(text):
    """Find which course the user is interested in"""
    text_lower = text.lower()
    
    for keyword in PYTHON_KEYWORDS:
        if keyword in text_lower:
            return "Python Full Stack"
    
    for keyword in JAVA_KEYWORDS:
        if keyword in text_lower:
            return "Java Full Stack"
    
    return None

def find_day_in_text(text):
    """Extract day of week from text"""
    text_lower = text.lower()
    
    for day in DAYS_OF_WEEK:
        if day in text_lower:
            return day.capitalize()
    
    return None

def find_time_in_text(text):
    """Extract time from text"""
    text_lower = text.lower()
    
    for time_slot, keywords in AVAILABLE_TIMES.items():
        for keyword in keywords:
            if keyword in text_lower:
                return time_slot
    
    return None

def get_faq_answer(question):
    """Get answer for a frequently asked question"""
    question_lower = question.lower().strip()
    
    for faq_q, answer in FAQS.items():
        if faq_q.lower() == question_lower:
            return answer
    
    # Check for partial matches
    for faq_q, answer in FAQS.items():
        if faq_q.lower() in question_lower or question_lower in faq_q.lower():
            return answer
    
    return None
