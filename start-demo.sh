#!/bin/bash

echo "🎯 Project Synapse - Quick Demo Start"
echo "====================================="
echo

echo "Step 1: Starting FastAPI Backend..."
cd backend
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

echo
echo "⚠️  IMPORTANT: Make sure you have created backend/.env with your OpenAI API key!"
echo "Example: OPENAI_API_KEY=your_key_here"
echo

echo "Starting backend server..."
osascript -e 'tell app "Terminal" to do script "cd \"'$(pwd)'\" && python3 main.py"' &

echo
echo "Step 2: Opening Classroom Beacon..."
cd ../frontend
if [[ "$OSTYPE" == "darwin"* ]]; then
    open index.html
else
    xdg-open index.html
fi

echo
echo "Step 3: Starting Mobile App..."
cd "../student-app/SynapseStudent"
echo
echo "⚠️  REMEMBER TO:"
echo "1. Update IP addresses in DashboardScreen.js and AttendanceScreen.js"
echo "2. Open Expo Go on your mobile device"
echo "3. Scan the QR code that will appear"
echo

osascript -e 'tell app "Terminal" to do script "cd \"'$(pwd)'\" && npx expo start"' &

echo
echo "🚀 Demo is starting! Check the opened terminals:"
echo "- Backend API: http://localhost:8000"
echo "- Beacon Page: Opened in browser"
echo "- Mobile App: Scan QR with Expo Go"
echo
echo "Happy demoing! 🎉"