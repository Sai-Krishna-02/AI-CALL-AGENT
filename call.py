"""
Call Launcher
Terminal script to initiate outbound calls using Twilio
Run: python call.py
"""

import os
import sys
import logging
from dotenv import load_dotenv
from twilio.rest import Client

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def validate_environment():
    """Validate required environment variables"""
    required_vars = [
        'TWILIO_ACCOUNT_SID',
        'TWILIO_AUTH_TOKEN',
        'TWILIO_FROM_NUMBER',
        'VOICE_WEBHOOK_URL'
    ]
    
    missing = []
    for var in required_vars:
        if not os.getenv(var):
            missing.append(var)
    
    if missing:
        logger.error(f"Missing required environment variables: {', '.join(missing)}")
        logger.error("Please check your .env file and ensure all variables are set correctly.")
        return False
    
    return True

def validate_phone_number(phone_number):
    """Validate phone number format"""
    # Remove spaces and hyphens
    phone = phone_number.replace(" ", "").replace("-", "")
    
    if not phone.startswith("+"):
        logger.error("Phone number must start with + and country code (e.g., +91XXXXXXXXXX)")
        return False
    
    # Remove + and check if all digits
    digits = phone[1:]
    if not digits.isdigit():
        logger.error("Phone number must contain only digits after country code")
        return False
    
    if len(digits) < 10:
        logger.error("Phone number must have at least 10 digits")
        return False
    
    return True

def initiate_call(phone_number):
    """Initiate outbound call using Twilio"""
    try:
        # Get credentials from environment
        account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        from_number = os.getenv('TWILIO_FROM_NUMBER')
        webhook_url = os.getenv('VOICE_WEBHOOK_URL')
        
        # Create Twilio client
        client = Client(account_sid, auth_token)
        
        logger.info(f"Initiating call to: {phone_number}")
        logger.info(f"From number: {from_number}")
        logger.info(f"Webhook URL: {webhook_url}")
        
        # Make the call
        call = client.calls.create(
            to=phone_number,
            from_=from_number,
            url=webhook_url,
            timeout=30
        )
        
        logger.info(f"✓ Call initiated successfully!")
        logger.info(f"Call SID: {call.sid}")
        logger.info(f"Call status: {call.status}")
        logger.info("The AI agent will introduce itself when the call is answered.")
        
        return call.sid
    
    except Exception as e:
        logger.error(f"Error initiating call: {str(e)}")
        logger.error("Possible reasons:")
        logger.error("1. Twilio credentials are invalid")
        logger.error("2. Twilio trial account - can only call verified numbers")
        logger.error("3. ngrok URL is not accessible")
        logger.error("4. Phone number format is incorrect")
        return None

def main():
    """Main entry point for call launcher"""
    print("\n" + "="*50)
    print("AI Call Sales Agent - Call Launcher")
    print("="*50 + "\n")
    
    # Validate environment
    if not validate_environment():
        print("\n❌ Setup incomplete. Please configure .env file.")
        print("Copy .env.example to .env and fill in your credentials.")
        sys.exit(1)
    
    # Get phone number from user
    print("This script will initiate an outbound call using Twilio.")
    print("Ensure your Flask server is running (python app.py) and ngrok is exposed.")
    print("\nEnter phone number to call:")
    print("Format: +91XXXXXXXXXX (include country code)")
    print("Example: +919876543210\n")
    
    phone_number = input("Phone number: ").strip()
    
    if not phone_number:
        logger.error("Phone number cannot be empty")
        sys.exit(1)
    
    # Validate phone number
    if not validate_phone_number(phone_number):
        sys.exit(1)
    
    # Initiate call
    print(f"\n{'='*50}")
    call_sid = initiate_call(phone_number)
    print(f"{'='*50}\n")
    
    if call_sid:
        print(f"✓ Call initiated. Call SID: {call_sid}")
        print("The AI agent will handle the conversation.")
        print("\nYou can monitor the conversation in app.py logs.")
        print("Bookings will be saved to student_bookings.json\n")
    else:
        print("❌ Failed to initiate call. Check logs above for details.\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
