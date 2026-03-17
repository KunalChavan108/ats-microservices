# ats_service.py
from dotenv import load_dotenv
import os

load_dotenv()

# Use environment variables for ATS API (can mock if needed)
BASE_URL = os.getenv("ATS_BASE_URL", "https://mock-ats.example.com")
API_KEY = os.getenv("ATS_API_KEY", "dummy_key")

# Mock jobs data from ATS
def get_jobs_from_ats():
    # This would normally call the ATS API
    return [
        {"id": "1", "title": "Backend Developer", "location": "Mumbai", "status": "OPEN"},
        {"id": "2", "title": "Frontend Developer", "location": "Bangalore", "status": "OPEN"},
    ]

# Mock function to send candidate to ATS
def create_candidate_in_ats(candidate):
    # Normally POST candidate data to ATS
    return {"status": "success", "candidate_id": candidate.id}

# Mock applications list from ATS
def get_applications():
    # Normally GET applications from ATS API
    return [
        {"candidate_id": "1", "job_id": "1", "status": "Applied"},
        {"candidate_id": "1", "job_id": "2", "status": "Interviewed"},
    ]

print("API KEY:", API_KEY)