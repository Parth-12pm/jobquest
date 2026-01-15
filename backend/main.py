from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from Database.db import engine, Base, SessionLocal
from Database.schemas import JobCreate, JobRead, JobUpdate
from Database.models import Job
from typing import List
from uuid import UUID
from contextlib import asynccontextmanager


from config import settings  # Import the settings

print(
    f"DEBUG: The app is using this database: {settings.database_url}"
)  # Print the URL


@asynccontextmanager
async def lifspan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="JobQuest API",lifespan=lifspan)



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def health_check():
    return {"status": "ok", "message": "Jobquest is running !"}


@app.post("/jobs", response_model=JobRead, status_code=status.HTTP_201_CREATED)
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    new_job = Job(**job.model_dump())

    db.add(new_job)
    db.commit()

    db.refresh(new_job)

    return new_job


@app.get("/jobs", response_model=List[JobRead], status_code=status.HTTP_200_OK)
def get_jobs(db: Session = Depends(get_db)):
    return db.query(Job).all()


@app.delete("/job/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job(id: UUID, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == id).first()

    if job is None:
        raise HTTPException(status_code=404, detail="Job Not Found")

    db.delete(job)
    db.commit()

    return


@app.put("/job/{id}", response_model=JobRead, status_code=status.HTTP_202_ACCEPTED)
def update_job(id: UUID, job: JobUpdate, db: Session = Depends(get_db)):
    db_job = db.query(Job).filter(Job.id == id).first()

    data = job.model_dump(exclude_unset=True)

    for key, value in data.items():
        setattr(db_job, key, value)

    db.commit()
    db.refresh(db_job)
    return db_job
