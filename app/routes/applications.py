from fastapi import APIRouter
from app.services import ats_service

router = APIRouter()

@router.get("/applications")
def get_applications():
    return {
        "applications": ats_service.get_applications()
    }