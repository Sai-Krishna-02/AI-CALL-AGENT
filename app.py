"""
Main Flask Application
AI Sales Agent with Twilio Integration
"""

import os
import json
import logging
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from twilio.twiml.voice_response import VoiceResponse, Gather
from twilio.rest import Client
import google.generativeai as genai

from knowledge_base import find_course_in_text, find_day_in_text, find_time_in_text
from course_booking import CourseBookingManager
from question_answerer import QuestionAnswerer
from sales_intelligence import SalesIntelligence
from booking_system import BookingSystem

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Twilio client
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_FROM_NUMBER = os.getenv('TWILIO_FROM_NUMBER')
VOICE_WEBHOOK_URL = os.getenv('VOICE_WEBHOOK_URL')

if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN:
    twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
else:
    twilio_client = None
    logger.warning("Twilio credentials not configured")

# Initialize Gemini client
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    gemini_client = genai.GenerativeModel('gemini-1.5-flash')
else:
    gemini_client = None
    logger.warning("Gemini API key not configured")

# Initialize business logic modules
booking_manager = CourseBookingManager()
question_answerer = QuestionAnswerer(gemini_client=gemini_client)
booking_system = BookingSystem()

# In-memory conversation state storage (use database in production)
conversation_states = {}

def get_or_create_sales_intelligence(call_sid):
    """Get or create SalesIntelligence instance for a call"""
    if call_sid not in conversation_states:
        sales_intelligence = SalesIntelligence(question_answerer=question_answerer)
        conversation_states[call_sid] = {
            'sales_intelligence': sales_intelligence,
            'from_number': None,
            'to_number': None
        }
    return conversation_states[call_sid]['sales_intelligence']

def get_sales_intelligence(call_sid):
    """Get SalesIntelligence instance for a call"""
    if call_sid in conversation_states:
        return conversation_states[call_sid]['sales_intelligence']
    return None

def cleanup_call_state(call_sid):
    """Clean up call state after call ends"""
    if call_sid in conversation_states:
        del conversation_states[call_sid]
        logger.info(f"Cleaned up state for call {call_sid}")

# Flask Routes
@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'service': 'AI Call Sales Agent',
        'version': '1.0.0'
    }), 200

@app.route('/', methods=['GET'])
def index():
    """Serve the dashboard"""
    try:
        return render_template('index.html')
    except Exception as e:
        logger.error(f"Error rendering dashboard: {e}")
        return jsonify({'error': 'Dashboard not available'}), 500

@app.route('/trigger_call', methods=['POST'])
def trigger_call():
    """Trigger outbound call to specified phone number"""
    try:
        data = request.get_json()
        phone_number = data.get('phone_number', '').strip()
        
        if not phone_number:
            return jsonify({'error': 'Phone number required'}), 400
        
        # Validate phone number
        if not booking_manager.validate_phone_number(phone_number):
            return jsonify({'error': 'Invalid phone number format. Use +91XXXXXXXXXX'}), 400
        
        # Check if Twilio is configured
        if not twilio_client:
            return jsonify({'error': 'Twilio not configured'}), 500
        
        # Make the call
        try:
            call = twilio_client.calls.create(
                to=phone_number,
                from_=TWILIO_FROM_NUMBER,
                url=VOICE_WEBHOOK_URL,
                timeout=30
            )
            
            logger.info(f"Call initiated: {call.sid} to {phone_number}")
            
            return jsonify({
                'success': True,
                'call_sid': call.sid,
                'status': call.status,
                'message': 'Call initiated successfully'
            }), 200
        
        except Exception as e:
            logger.error(f"Error making call: {str(e)}")
            error_msg = str(e)
            if 'trial' in error_msg.lower():
                error_msg = 'Twilio trial account can only call verified numbers'
            return jsonify({'error': error_msg}), 400
    
    except Exception as e:
        logger.error(f"Error in trigger_call: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/voice', methods=['POST'])
def voice():
    """
    Twilio Voice Webhook
    Handles initial call answered event
    """
    try:
        call_sid = request.values.get('CallSid')
        from_number = request.values.get('From')
        to_number = request.values.get('To')
        
        logger.info(f"Call received: {call_sid} from {from_number} to {to_number}")
        
        # Initialize sales intelligence for this call
        sales_intelligence = get_or_create_sales_intelligence(call_sid)
        conversation_states[call_sid]['from_number'] = from_number
        conversation_states[call_sid]['to_number'] = to_number
        
        # Store phone number for booking
        sales_intelligence.student_phone = from_number
        
        # Create TwiML response
        response = VoiceResponse()
        
        # Get initial greeting
        greeting = sales_intelligence.get_introduction_message()
        
        # Speak greeting
        response.say(
            greeting,
            voice='Polly',
            language='en-IN'
        )
        
        # Gather speech input
        gather = Gather(
            input='speech',
            timeout=5,
            language='en-IN',
            action='/process',
            method='POST',
            num_digits=1
        )
        gather.say(
            'Please tell me if you are interested in learning full stack development.',
            voice='Polly',
            language='en-IN'
        )
        response.append(gather)
        
        # Fallback if no input
        response.redirect('/voice')
        
        logger.info(f"Initial greeting sent for call {call_sid}")
        
        return str(response)
    
    except Exception as e:
        logger.error(f"Error in voice route: {e}")
        response = VoiceResponse()
        response.say('Sorry, there was an error. Goodbye.')
        return str(response)

@app.route('/process', methods=['POST'])
def process():
    """
    Process user speech input and respond
    Main conversation engine
    """
    try:
        call_sid = request.values.get('CallSid')
        speech_result = request.values.get('SpeechResult', '').strip()
        from_number = request.values.get('From')
        to_number = request.values.get('To')
        
        logger.info(f"Processing input for call {call_sid}: '{speech_result}'")
        
        # Get sales intelligence for this call
        sales_intelligence = get_sales_intelligence(call_sid)
        if not sales_intelligence:
            logger.error(f"No sales intelligence found for call {call_sid}")
            response = VoiceResponse()
            response.say('Connection lost. Please call again.')
            return str(response)
        
        # Process user input
        if not speech_result:
            ai_response = sales_intelligence.handle_empty_input()
        else:
            ai_response = sales_intelligence.process_user_input(speech_result, from_number)
        
        logger.info(f"AI Response for {call_sid}: '{ai_response}'")
        
        # Create TwiML response
        response = VoiceResponse()
        
        # Speak the response
        response.say(
            ai_response,
            voice='Polly',
            language='en-IN'
        )
        
        # Check if call should end
        if sales_intelligence.should_end_call():
            logger.info(f"Ending call {call_sid}")
            response.hangup()
            
            # Try to save booking if we have all info
            if sales_intelligence.can_create_booking():
                try:
                    booking = booking_system.create_booking(
                        student_name=sales_intelligence.student_name,
                        student_phone=sales_intelligence.student_phone,
                        course_name=sales_intelligence.selected_course,
                        demo_date=sales_intelligence.selected_day,
                        demo_time=sales_intelligence.selected_time
                    )
                    
                    if booking and booking_system.save_booking(booking):
                        logger.info(f"Booking saved for {sales_intelligence.student_name}: {booking}")
                    else:
                        logger.warning(f"Failed to save booking for call {call_sid}")
                
                except Exception as e:
                    logger.error(f"Error saving booking: {e}")
            
            # Cleanup state
            cleanup_call_state(call_sid)
        
        else:
            # Continue conversation
            gather = Gather(
                input='speech',
                timeout=5,
                language='en-IN',
                action='/process',
                method='POST',
                num_digits=1
            )
            gather.say(
                'Please respond.',
                voice='Polly',
                language='en-IN'
            )
            response.append(gather)
            
            # Fallback
            response.redirect('/process')
        
        return str(response)
    
    except Exception as e:
        logger.error(f"Error in process route: {e}")
        response = VoiceResponse()
        response.say('There was an error. Please try again.')
        response.hangup()
        return str(response)

@app.route('/bookings', methods=['GET'])
def get_bookings():
    """Get all bookings (API endpoint for dashboard)"""
    try:
        bookings = booking_system.get_all_bookings()
        stats = booking_system.get_booking_stats()
        
        return jsonify({
            'success': True,
            'bookings': bookings,
            'stats': stats,
            'total_count': len(bookings)
        }), 200
    
    except Exception as e:
        logger.error(f"Error retrieving bookings: {e}")
        return jsonify({'error': 'Failed to retrieve bookings'}), 500

@app.route('/status', methods=['GET'])
def status():
    """Get system status and configuration"""
    return jsonify({
        'status': 'running',
        'twilio_configured': bool(twilio_client),
        'gemini_configured': bool(gemini_client),
        'active_calls': len(conversation_states),
        'bookings_file': booking_system.bookings_file
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal error: {error}")
    return jsonify({'error': 'Internal server error'}), 500

def main():
    """Run the Flask application"""
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    
    logger.info(f"Starting AI Call Sales Agent on port {port}")
    logger.info(f"Dashboard: http://localhost:{port}/")
    logger.info(f"Make sure ngrok is running and VOICE_WEBHOOK_URL is set in .env")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )

if __name__ == '__main__':
    main()
