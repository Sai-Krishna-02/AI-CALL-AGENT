# AI Call Sales Agent

A complete, working AI-powered outbound calling system that uses **real Twilio calls** to connect with potential students. The AI agent speaks naturally, listens to responses, answers questions, and books demo classes for programming courses.

## Features

✅ **Real Outbound Calls** - Uses Twilio to make actual phone calls  
✅ **AI Conversation Engine** - Natural dialogue using speech recognition and Gemini AI  
✅ **Course Knowledge Base** - Information about Python and Java Full Stack courses  
✅ **Intelligent Q&A** - Answers questions from knowledge base or uses Gemini for complex queries  
✅ **Demo Booking System** - Collects student info and saves bookings to JSON  
✅ **Multi-Turn Conversations** - Maintains state across multiple speech exchanges  
✅ **Web Dashboard** - UI to trigger calls and view bookings  
✅ **Terminal Launcher** - Simple Python script to initiate calls  
✅ **Telugu-English Mix** - Natural conversational language with cultural relevance  
✅ **Error Handling** - Graceful fallbacks if APIs fail  

## Project Structure

```
AI_Call_Agent/
├── app.py                  # Main Flask application with Twilio webhooks
├── call.py                 # Terminal script to initiate outbound calls
├── knowledge_base.py       # Course info and FAQs
├── course_booking.py       # Booking flow management
├── question_answerer.py    # Q&A logic with Gemini integration
├── sales_intelligence.py   # Conversation state machine
├── booking_system.py       # JSON file-based booking storage
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore             # Git ignore rules
├── student_bookings.json  # Stored bookings
│
├── templates/
│   └── index.html         # Web dashboard HTML
│
└── static/
    ├── app.js             # Dashboard JavaScript
    └── style.css          # Dashboard styles
```

## Setup Instructions

### Step 1: Prerequisites

- Python 3.12+
- Twilio Account (free trial available)
- Google Gemini API Key
- ngrok (for exposing local server)

### Step 2: Get Twilio Credentials

1. Visit [Twilio Console](https://www.twilio.com/console)
2. Copy your **Account SID**
3. Copy your **Auth Token**
4. Get a Twilio phone number from Phone Numbers > Manage > Buy a Number
5. Keep these safe - you'll need them for `.env`

### Step 3: Get Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/apikey)
2. Click "Create API Key"
3. Copy the key - you'll need it for `.env`

### Step 4: Install Dependencies

```bash
cd AI_Call_Agent
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

1. Copy `.env.example` to `.env`
2. Fill in your credentials:

```bash
# .env
TWILIO_ACCOUNT_SID=your_sid_here
TWILIO_AUTH_TOKEN=your_token_here
TWILIO_FROM_NUMBER=+1234567890
VOICE_WEBHOOK_URL=https://your-ngrok-url.ngrok.io/voice
GEMINI_API_KEY=your_gemini_key_here
PORT=5000
DEBUG=False
```

### Step 6: Setup ngrok

ngrok exposes your local Flask server publicly so Twilio can reach it:

```bash
# Download from https://ngrok.com
# Run in separate terminal:
ngrok http 5000

# You'll see output like:
# Forwarding: https://abc123def456.ngrok.io -> http://localhost:5000
# Copy the https URL and update VOICE_WEBHOOK_URL in .env
```

## Running the Application

### Terminal 1: Start Flask Server

```bash
python app.py

# Output:
# Starting AI Call Sales Agent on port 5000
# Dashboard: http://localhost:5000/
```

### Terminal 2: Expose with ngrok

```bash
ngrok http 5000

# Copy the https:// URL and update VOICE_WEBHOOK_URL in .env
```

### Terminal 3: Make Calls (Choose One)

**Option A: Web Dashboard**
- Visit http://localhost:5000/
- Enter phone number with country code (e.g., +91XXXXXXXXXX)
- Click "Make Call"

**Option B: Terminal Script**
```bash
python call.py

# Prompts for phone number:
# Enter phone number to call: +91XXXXXXXXXX
```

## Call Flow

1. **Initial Call** - Agent calls the number
2. **Greeting** - "Hello, I'm Ajay from Ten Thousand Coders..."
3. **Interest Check** - "Are you interested in learning Full Stack?"
4. **Course Selection** - "Python Full Stack or Java Full Stack?"
5. **Course Info** - Agent explains the selected course
6. **Q&A** - Student asks questions, agent answers
7. **Demo Offer** - "Would you like a free demo class?"
8. **Booking** - Student selects day, time, provides name
9. **Confirmation** - Agent confirms all details
10. **Closing** - Professional goodbye, booking saved
11. **Booking Saved** - Details stored in `student_bookings.json`

## Booking Storage

Bookings are saved as JSON with this structure:

```json
{
  "student_name": "Rajesh Kumar",
  "student_phone": "+919876543210",
  "course_name": "Python Full Stack",
  "demo_date": "Monday",
  "demo_time": "2:00 PM",
  "booking_date": "2024-12-15",
  "booking_time": "14:30:45",
  "booking_status": "confirmed",
  "id": "a1b2c3d4"
}
```

View bookings:
- **Web Dashboard**: http://localhost:5000/bookings
- **JSON File**: Open `student_bookings.json`

## Courses Offered

### Python Full Stack
- **Duration**: 8 weeks
- **Fee**: ₹12,000
- **Topics**: Python, Django, Flask, React, REST APIs, Databases, Git
- **Projects**: E-commerce, Social Media, Chat App, Portfolio, API Projects
- **Avg Salary**: 5-8 LPA
- **Perks**: Placement assistance, internships, certificates, lifetime access

### Java Full Stack
- **Duration**: 10 weeks
- **Fee**: ₹14,000
- **Topics**: Java, Spring Boot, React, Databases, Microservices
- **Avg Salary**: 6-9 LPA
- **Perks**: Same as Python track

## AI Features

### Speech Recognition
- Language: English (India)
- Timeout: 5 seconds per response
- Fallback: Text-based if speech fails

### Gemini Integration
- Handles complex questions
- Falls back to knowledge base
- Respects course info constraints
- Never invents features or pricing

### Conversation States
- Introduction
- Interest check
- Course selection
- Q&A
- Demo booking
- Date/time selection
- Name collection
- Confirmation
- Call closing

## Error Handling

The system handles:
- ✓ Missing Twilio credentials
- ✓ Missing Gemini API key
- ✓ Invalid phone numbers
- ✓ Twilio trial restrictions
- ✓ ngrok unavailable
- ✓ Gemini API failures
- ✓ Empty/unclear speech
- ✓ Invalid inputs
- ✓ File storage errors

## Dashboard Features

- **System Status**: Shows if Twilio and Gemini are configured
- **Call Initiation**: Enter phone number and trigger call
- **Bookings List**: View all confirmed bookings
- **Booking Stats**: See breakdown by course
- **Real-time Updates**: Bookings refresh every 10 seconds
- **Responsive Design**: Works on mobile and desktop

## Customization

### Change Course Information
Edit `knowledge_base.py`:
- Modify `COURSE_INFO` dictionary
- Add/edit FAQs
- Update course keywords

### Customize Agent Behavior
Edit `sales_intelligence.py`:
- Change conversation flow in `process_user_input()`
- Modify stage-specific messages
- Add new conversation states

### Update Greeting
Edit `app.py` in `/voice` route:
- Modify `get_introduction_message()`
- Change voice (currently using Polly, en-IN)

## Troubleshooting

### "Twilio credentials not configured"
- Copy `.env.example` to `.env`
- Fill in all Twilio values from console

### "ngrok URL not accessible"
- Ensure ngrok is running in Terminal 2
- Copy the https:// URL (not http://)
- Update `VOICE_WEBHOOK_URL` in `.env`
- Restart Flask server

### "No speech detected"
- Check microphone permissions on receiving phone
- Increase timeout in `app.py` line 224

### "Call fails on trial account"
- Twilio trial can only call verified phone numbers
- Add verified numbers in Twilio console
- Or upgrade to paid account

### "Gemini API errors"
- Verify API key is correct
- Check API quota at aistudio.google.com
- System falls back to knowledge base if Gemini fails

## Production Considerations

⚠️ **Before going to production:**
- Use environment variables, never hardcode secrets
- Set `DEBUG=False` in `.env`
- Use a proper database instead of JSON
- Implement call rate limiting
- Add authentication to dashboard
- Use HTTPS everywhere
- Monitor Twilio costs
- Add comprehensive logging
- Implement call recordings (if required)
- Comply with telecom regulations in your region

## Example Conversation

```
Agent: "Hello ब्रो! नेु Ajay, Ten Thousand Coders नुंदी. 
        Full Stack programming courses गुरुंदी मात्लादतीकी 
        call चेशानु. Software development नेर्चुकोवदीकी 
        interested ఉన్నావా బ్రో?"

Student: "Yes, I'm interested"

Agent: "Perfect! We offer two main programs: 
       Python Full Stack - 8 weeks, 12,000 rupees,
       or Java Full Stack - 10 weeks, 14,000 rupees. 
       Which one interests you?"

Student: "Python"

Agent: "Nice బ్రో! Python Full Stack course 
       8 weeks ఉంటుంది, fee 12,000 INR. 
       Python, Django, Flask, React and real projects నేర్చుకుంటావు. 
       Placement assistance కూడా ఉంటుంది. 
       Demo class బుక్ చేద్దాం?"

Student: "What's the average salary?"

Agent: "Python Full Stack graduates typically earn 5-8 LPA 
       after placement. More questions?"

Student: "No, let's book the demo"

Agent: "Perfect! Free demo class బుక్ చేద్దాం. 
       ఏ రోజు suitable ఉంటుంది? 
       Monday నుండి Friday, ఏదైనా."

Student: "Monday"

Agent: "Great! Monday కు book చేద్దాం. 
       ఏ టైమ్ convenient? 10 AM, 2 PM, లేదా 4 PM?"

Student: "2 PM"

Agent: "2:00 PM slot బాగుందా బ్రో? Perfect! 
       Your name కనుక?"

Student: "Rajesh Kumar"

Agent: "Perfect బ్రో! Your demo class confirmed. 
       Student: Rajesh Kumar, 
       Course: Python Full Stack, 
       Date: Monday, 
       Time: 2:00 PM. 
       We'll send you a reminder SMS."

Agent: "Thank you చాలా బ్రో! 
       నిన్ను demo class లో చూసుకుంటాం. 
       ఉండుకోండి excited! 
       Ten Thousand Coders - మీ success journey 
       ఇక్కడ నుండి ఆరంభం! Bye బ్రో!"

[Booking saved to student_bookings.json]
[Call ends]
```

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Dashboard UI |
| `/health` | GET | Health check |
| `/status` | GET | System status (JSON) |
| `/trigger_call` | POST | Initiate outbound call |
| `/voice` | POST | Initial Twilio webhook (call answered) |
| `/process` | POST | Main conversation engine |
| `/bookings` | GET | Get all bookings (JSON) |

## Technology Stack

- **Backend**: Flask 3.0.0
- **Calling**: Twilio 9.0.4
- **AI**: Google Generative AI (Gemini)
- **Storage**: JSON files
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Environment**: Python 3.12, python-dotenv 1.0.0
- **Server**: ngrok (local development)

## Security Notes

✓ Never commit `.env` file  
✓ Use `.env.example` for template  
✓ Keep auth tokens private  
✓ Validate all user inputs  
✓ Don't log sensitive data  
✓ Use HTTPS in production  
✓ Implement rate limiting  
✓ Add CSRF protection for dashboard  

## License

This project is for educational purposes. Ensure compliance with:
- Twilio Terms of Service
- Google AI Terms
- Telecom regulations in your country
- Privacy laws (GDPR, CCPA, etc.)
- Anti-spam/robocall regulations

## Support

For issues:
1. Check error messages in Terminal 1 logs
2. Verify all `.env` values are correct
3. Ensure ngrok is running and URL is updated
4. Check Twilio console for call status
5. Review Flask logs for API errors

## Future Enhancements

- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Call recording and analysis
- [ ] SMS follow-ups
- [ ] Email confirmations
- [ ] Calendar integration
- [ ] Multi-language support
- [ ] Advanced NLP for intent detection
- [ ] Analytics dashboard
- [ ] A/B testing framework
- [ ] CRM integration

---

**Built with ❤️ for education and sales automation**

Start your first call: `python call.py`
