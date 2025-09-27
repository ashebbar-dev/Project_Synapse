from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Optional
import time
import random
import string
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="Project Synapse API",
    description="Cheat-proof attendance system and AI mentor",
    version="1.0.0"
)

# CORS middleware for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# In-memory storage for challenges (in production, use Redis or database)
challenges_store: Dict[str, Dict] = {}

# Mock student data
STUDENT_PROFILES = {
    "alex": {
        "name": "Alex Johnson",
        "major": "Computer Science",
        "year": "Junior",
        "interests": ["programming", "artificial intelligence", "web development"],
        "schedule": {
            "current_time": "2:00 PM",
            "next_class": "Data Structures at 3:30 PM",
            "free_time": "1.5 hours"
        },
        "academic_strengths": ["mathematics", "problem-solving", "logical thinking"],
        "goals": ["improve coding skills", "build portfolio projects", "prepare for internships"]
    },
    "sarah": {
        "name": "Sarah Chen",
        "major": "History",
        "year": "Sophomore",
        "interests": ["research", "writing", "archaeology"],
        "schedule": {
            "current_time": "11:00 AM",
            "next_class": "World History at 1:00 PM",
            "free_time": "2 hours"
        },
        "academic_strengths": ["research", "critical thinking", "writing"],
        "goals": ["improve research skills", "publish undergraduate research", "prepare for graduate school"]
    }
}

# Pydantic models
class ChallengeRequest(BaseModel):
    room_id: str

class VerificationRequest(BaseModel):
    student_id: str
    room_id: str
    nonce: str

class ChallengeResponse(BaseModel):
    nonce: str
    timestamp: float

class VerificationResponse(BaseModel):
    status: str
    reason: Optional[str] = None

class RecommendationResponse(BaseModel):
    recommendation: str
    student_name: str

def generate_nonce() -> str:
    """Generate a random 8-character string"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

@app.get("/")
async def root():
    return {"message": "Project Synapse API - Cheat-proof attendance and AI mentor"}

@app.get("/challenge/{room_id}", response_model=ChallengeResponse)
async def get_challenge(room_id: str):
    """Generate a new challenge for the specified room"""
    nonce = generate_nonce()
    timestamp = time.time()

    # Store the challenge
    challenges_store[room_id] = {
        "nonce": nonce,
        "timestamp": timestamp
    }

    return ChallengeResponse(nonce=nonce, timestamp=timestamp)

@app.post("/verify", response_model=VerificationResponse)
async def verify_attendance(request: VerificationRequest):
    """Verify attendance using the proximity challenge"""
    room_id = request.room_id
    submitted_nonce = request.nonce

    # Check if challenge exists for this room
    if room_id not in challenges_store:
        return VerificationResponse(
            status="failure",
            reason="no_active_challenge"
        )

    stored_challenge = challenges_store[room_id]
    stored_nonce = stored_challenge["nonce"]
    stored_timestamp = stored_challenge["timestamp"]

    current_time = time.time()
    time_diff = current_time - stored_timestamp

    # Verify nonce matches and is within time window (1.5 seconds)
    if submitted_nonce != stored_nonce:
        return VerificationResponse(
            status="failure",
            reason="invalid_nonce"
        )

    if time_diff > 1.5:
        return VerificationResponse(
            status="failure",
            reason="timeout"
        )

    return VerificationResponse(status="success")

@app.get("/recommendation/{student_id}", response_model=RecommendationResponse)
async def get_recommendation(student_id: str):
    """Get personalized AI recommendation for student"""

    # Get student profile
    if student_id not in STUDENT_PROFILES:
        raise HTTPException(status_code=404, detail="Student not found")

    profile = STUDENT_PROFILES[student_id]

    # Construct system prompt
    system_prompt = f"""
    You are Synapse Mentor, an AI assistant designed to help students make the most of their free time between classes.

    Student Profile:
    - Name: {profile['name']}
    - Major: {profile['major']}
    - Year: {profile['year']}
    - Current Time: {profile['schedule']['current_time']}
    - Next Class: {profile['schedule']['next_class']}
    - Available Free Time: {profile['schedule']['free_time']}
    - Interests: {', '.join(profile['interests'])}
    - Academic Strengths: {', '.join(profile['academic_strengths'])}
    - Goals: {', '.join(profile['goals'])}

    Provide a personalized, actionable recommendation for how this student should spend their free time.
    Make it specific to their major, interests, and goals. Keep it concise but motivating.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": "I have some free time. What should I do?"}
            ],
            max_tokens=200,
            temperature=0.7
        )

        recommendation = response.choices[0].message.content

        return RecommendationResponse(
            recommendation=recommendation,
            student_name=profile['name']
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI service error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)