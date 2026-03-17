from fastapi import APIRouter
from app.services import ats_service  # connect to your ATS layer

router = APIRouter()

@router.get("/ats-jobs")
def ats_jobs():
    jobs = ats_service.get_jobs_from_ats()  # fetch jobs from ATS (mock for now)
    return {"jobs": jobs}