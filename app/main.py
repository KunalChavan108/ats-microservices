#main.py
from fastapi import FastAPI
from app.routes import jobs, candidates, applications
app=FastAPI()

app.include_router(jobs.router)
app.include_router(candidates.router)
app.include_router(applications.router)

@app.get("/")
def root():
    return{"message":"ATS Microservice running"}