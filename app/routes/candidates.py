from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from app.services import ats_service

router = APIRouter()

class Candidate(BaseModel):
    id: str
    name: str
    email: str
    skills: List[str]

candidates = []

@router.post("/candidates")
def create_candidate(candidate: Candidate):
    # Save locally
    candidates.append(candidate)

    # Send to ATS
    ats_response = ats_service.create_candidate_in_ats(candidate)

    return {
        "message": "Candidate added successfully",
        "candidate": candidate,
        "ats_response": ats_response
    }

@router.get("/candidates")
def list_candidates():
    return candidates