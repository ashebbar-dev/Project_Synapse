@echo off
echo 🎯 Project Synapse - Quick Demo Start
echo =====================================
echo.

echo Step 1: Starting FastAPI Backend...
cd backend
echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo ⚠️  IMPORTANT: Make sure you have created backend/.env with your OpenAI API key!
echo Example: OPENAI_API_KEY=your_key_here
echo.

echo Starting backend server...
start "Synapse Backend" cmd /k "python main.py"

echo.
echo Step 2: Starting Frontend Server...
cd frontend
start "Synapse Frontend" cmd /k "python serve.py"
cd ..

echo.
echo Step 3: Starting Mobile App...
cd "student-app/SynapseStudent"
echo.
echo ⚠️  REMEMBER TO:
echo 1. Update IP addresses in DashboardScreen.js and AttendanceScreen.js
echo 2. Open Expo Go on your mobile device
echo 3. Scan the QR code that will appear
echo.

start "Synapse Mobile" cmd /k "npx expo start"

echo.
echo 🚀 Demo is starting! Check the opened windows:
echo - Backend API: http://localhost:8000
echo - Frontend: http://localhost:3000
echo - Mobile App: Scan QR with Expo Go
echo.
echo Happy demoing! 🎉