# 🎯 Project Synapse - Proof of Concept

A cheat-proof attendance system and AI mentor for educational institutions.

## 🚀 Overview

Project Synapse demonstrates two innovative components:
1. **Proximity Challenge Attendance System** - Uses synchronized QR codes and ultrasonic audio to ensure physical presence
2. **Synapse Mentor** - AI-powered personalized recommendations for students

## 📁 Project Structure

```
Project_Synapse2/
├── backend/                 # FastAPI server
│   ├── main.py             # Main API application
│   ├── requirements.txt    # Python dependencies
│   └── .env.example        # Environment variables template
├── frontend/               # Classroom beacon web page
│   └── index.html          # Interactive beacon display
└── student-app/            # React Native Expo app
    └── SynapseStudent/     # Mobile application
        ├── App.js          # Main app with navigation
        └── screens/        # Screen components
            ├── DashboardScreen.js
            └── AttendanceScreen.js
```

## 🛠️ Setup Instructions

### Prerequisites

1. **Python 3.9+** installed
2. **Node.js 18+** and npm installed
3. **Expo CLI**: `npm install -g expo-cli`
4. **OpenAI API Key** (for AI mentor feature)
5. **Mobile device** with Expo Go app installed

### Step 1: Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create environment file:
   ```bash
   cp .env.example .env
   ```

4. Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. Start the FastAPI server:
   ```bash
   python main.py
   ```

   The API will be available at `http://localhost:8000`

### Step 2: Classroom Beacon Setup

1. Open `frontend/index.html` in a web browser
2. The beacon will automatically start generating QR codes and ultrasonic signals
3. Keep this page open on a secondary monitor or tablet for the demo

### Step 3: Mobile App Setup

1. Navigate to the student app directory:
   ```bash
   cd student-app/SynapseStudent
   ```

2. Start the Expo development server:
   ```bash
   npx expo start
   ```

3. **Important**: Update the IP address in the app:
   - Find your computer's IP address (use `ipconfig` on Windows or `ifconfig` on Mac/Linux)
   - Edit `screens/DashboardScreen.js` and `screens/AttendanceScreen.js`
   - Replace `192.168.1.100` with your actual IP address in the `API_BASE` constant

4. Open Expo Go on your mobile device and scan the QR code to load the app

## 🎬 Demo Flow

### 1. Introduction (30 seconds)
- Explain the problem: "Manual attendance is slow and easy to cheat"
- Show both apps running (beacon page and mobile app)

### 2. Attendance Demo (1 minute)
- Open mobile app dashboard
- Tap "Mark Attendance"
- Point camera at beacon QR code
- Show instant "Success!" message
- Demonstrate cheat-proof nature by trying to scan a screenshot (fails)

### 3. AI Mentor Demo (30 seconds)
- Return to dashboard
- Tap "Ask Synapse Mentor"
- Show personalized AI recommendation
- Optionally: Change student profile in backend and show different recommendation

## 🔧 Technical Details

### Proximity Challenge System

**How it works:**
1. Beacon generates random 8-character nonce every second
2. QR code displays the nonce visually
3. Ultrasonic audio broadcasts the nonce using Frequency-Shift Keying (FSK)
4. Mobile app must detect both QR and audio simultaneously
5. Backend verifies nonce within 1.5-second time window

**Security Features:**
- Time-synchronized challenges prevent replay attacks
- Dual-channel verification (visual + audio) prevents screen recording
- Short time window prevents delayed submission

### AI Mentor System

**Features:**
- Personalized recommendations based on student profile
- Considers major, interests, schedule, and goals
- Uses OpenAI GPT-3.5-turbo for intelligent responses
- Contextual suggestions for free time between classes

## 🔗 API Endpoints

- `GET /challenge/{room_id}` - Generate new attendance challenge
- `POST /verify` - Verify attendance submission
- `GET /recommendation/{student_id}` - Get AI mentor recommendation

Full API documentation available at `http://localhost:8000/docs` when backend is running.

## 📱 Mobile App Features

- **Dashboard**: Central hub with quick actions and AI recommendations
- **QR Scanner**: Real-time camera scanning with proximity verification
- **Status Indicators**: Visual feedback for QR detection, audio signal, and permissions
- **Error Handling**: Clear messages for connection issues and verification failures

## 🎯 Demo Tips

1. **Preparation**: Ensure all components are running before the demo
2. **Network**: Use the same WiFi network for all devices
3. **Audio**: Test ultrasonic audio (may be barely audible)
4. **Lighting**: Ensure good lighting for QR code scanning
5. **Backup Plan**: Have screenshots ready to show the app flow if needed

## 🔍 Troubleshooting

### Common Issues

**"Connection Error" in mobile app:**
- Verify backend is running at `http://localhost:8000`
- Check IP address in mobile app code
- Ensure devices are on same network

**QR scanning not working:**
- Check camera permissions in Expo Go
- Ensure good lighting and clear view of beacon
- Try different distances from screen

**Audio not detected:**
- Microphone permission required in mobile app
- Ultrasonic audio may not work on all devices
- Demo will work with QR code only

**AI recommendations failing:**
- Check OpenAI API key in `.env` file
- Verify internet connection
- Check API quota/billing status

## 🚀 Next Steps

This PoC demonstrates core functionality. Production implementation would include:

- **Database integration** (PostgreSQL/MongoDB)
- **User authentication** and role management
- **Real-time attendance dashboard** for instructors
- **Advanced audio processing** (FFT analysis)
- **Mobile device management** (MDM) integration
- **Analytics and reporting** features
- **Multi-room support** with geofencing

## 📄 License

This is a proof of concept demonstration. All rights reserved.

---

**Project Synapse v1.0** - Transforming education through intelligent presence verification and personalized mentorship.