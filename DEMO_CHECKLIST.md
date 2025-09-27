# 🎯 Project Synapse Demo Checklist

## Pre-Demo Setup (5 minutes)

### ✅ Backend Preparation
- [ ] Navigate to `backend/` directory
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Create `.env` file with OpenAI API key: `OPENAI_API_KEY=your_key_here`
- [ ] Start server: `python main.py`
- [ ] Verify API is running: Open `http://localhost:8000` in browser
- [ ] Test endpoints: `http://localhost:8000/docs`

### ✅ Network Configuration
- [ ] Find your computer's IP address:
  - Windows: `ipconfig` (look for IPv4 Address)
  - Mac/Linux: `ifconfig` (look for inet)
- [ ] Update IP in mobile app files:
  - `student-app/SynapseStudent/screens/DashboardScreen.js` line 11
  - `student-app/SynapseStudent/screens/AttendanceScreen.js` line 9
  - Replace `192.168.1.100` with your actual IP

### ✅ Classroom Beacon Setup
- [ ] Open `frontend/index.html` in web browser
- [ ] Position on secondary monitor/tablet for easy viewing
- [ ] Verify QR codes are generating (changes every second)
- [ ] Check status indicators are green
- [ ] Audio permission granted (click page if needed)

### ✅ Mobile App Setup
- [ ] Navigate to `student-app/SynapseStudent/`
- [ ] Start Expo: `npx expo start`
- [ ] Install Expo Go app on mobile device
- [ ] Scan QR code with Expo Go to load app
- [ ] Verify app opens to dashboard
- [ ] Test navigation to attendance screen
- [ ] Grant camera and microphone permissions

### ✅ Demo Environment
- [ ] Good lighting for QR code scanning
- [ ] All devices on same WiFi network
- [ ] Backup screenshots ready (in case of technical issues)
- [ ] Phone charged and ready
- [ ] Presentation notes prepared

---

## 🎬 Demo Script (3-4 minutes)

### Introduction (30 seconds)
"Today I'm presenting Project Synapse, a cheat-proof attendance system with AI mentorship. The problem? Manual attendance wastes time and students can easily cheat by having friends mark them present."

### Attendance Demo (90 seconds)

**Show the Problem:**
- "Here's our classroom beacon generating live challenges"
- "And here's the student mobile app"

**Demonstrate Solution:**
- Open mobile app dashboard
- "The student taps 'Mark Attendance'"
- Point camera at beacon QR code
- "The system verifies both QR code and ultrasonic audio"
- Show success message with instant verification

**Prove Security:**
- Take screenshot of QR code
- Try to scan the screenshot
- "See? Screenshots don't work - the audio signal is missing and the QR expires in 1.5 seconds"

### AI Mentor Demo (60 seconds)
- Return to dashboard
- "Now the transformative part - AI mentorship"
- Tap "Ask Synapse Mentor"
- "The AI knows this student's schedule, major, and goals"
- Show personalized recommendation
- "Every suggestion is contextual and actionable"

### Conclusion (30 seconds)
"This isn't just about tracking attendance - it's about transforming educational time. The system prevents cheating while providing intelligent guidance for productive learning."

---

## 🔧 Troubleshooting During Demo

### If QR Scanner Doesn't Work:
- Check camera permissions in Expo Go
- Ensure good lighting
- Move closer/further from screen
- Have backup screenshots ready

### If Backend Connection Fails:
- Verify IP address is correct in mobile app
- Check all devices on same WiFi
- Show API documentation at `http://localhost:8000/docs`

### If AI Recommendation Fails:
- Check internet connection
- Verify OpenAI API key is correct
- Show the API response in browser instead

### Emergency Backup Plan:
- Use pre-recorded screen captures
- Walk through static screenshots
- Focus on explaining the concept and security model

---

## 🎯 Key Demo Points to Emphasize

1. **Real-time Security**: QR codes change every second
2. **Dual-channel Verification**: Both visual and audio required
3. **Proximity Requirement**: Must be physically present
4. **AI Intelligence**: Personalized, contextual recommendations
5. **Production Ready**: Scalable architecture with FastAPI and React Native

---

## 📊 Demo Success Metrics

- [ ] Successful QR code scan and verification
- [ ] Failed verification attempt with screenshot
- [ ] AI recommendation displayed successfully
- [ ] Audience understands security concept
- [ ] Questions about implementation details

---

## 🚀 Post-Demo

### Immediate Follow-up:
- [ ] Share GitHub repository (if applicable)
- [ ] Provide technical architecture overview
- [ ] Discuss scaling and production considerations
- [ ] Answer implementation questions

### Future Enhancements to Mention:
- Database integration for persistence
- Multi-room support with geofencing
- Instructor dashboard with analytics
- Advanced audio processing (FFT analysis)
- Integration with existing LMS systems

---

**Good luck with your demo! 🎉**