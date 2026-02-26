import os
from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from database import SessionLocal
import models


router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR,exist_ok=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/candidates/")
def create_candidate(
    full_name: str = Form(...),
    dob: str = Form(...),
    contact_number: str = Form(...),
    address: str = Form(...),
    education: str = Form(...),
    graduation_year: int = Form(...),
    experience: int = Form(...),
    skills: str = Form(...),
    resume: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_path = f"{UPLOAD_DIR}/{resume.filename}"
    with open(file_path,"wb") as buffer:
        buffer.write(resume.file.read())
    candidate = models.Candidate(
        full_name=full_name,
        dob=dob,
        contact_number=contact_number,
        address=address,
        education=education,
        graduation_year=graduation_year,
        experience=experience,
        skills=skills,
        resume_file=file_path
    )
    db.add(candidate)
    db.commit()
    db.refresh(candidate)

    return{"message":"Candidate created","id":candidate.id}
@router.get("/Candidates")
def list_candidates(
    skill:str = None,
    experience:int = None,
    graduation_year:int = None,
    db:Session = Depends(get_db)
      ):

     query = db.query(models.Candidate)

     if skill:
      query = query.filter(models.Candidate.skills.contains(skill))
     if experience:
      query = query.filter(models.Candidate.experience >= experience)
     if graduation_year:
      query = query.filter(models.Candidate.graduation_year == graduation_year)
     return query.all()
@router.get("/Candidates/{candidate_id}")
def get_candidate(candidate_id:int,db:Session = Depends(get_db)):
   return db.query(models.Candidate).filter(models.Candidate.id == candidate_id).first()

@router.delete("/Candidates/{candidate_id}")
def delete_candidate(candidate_id:int,db:Session = Depends(get_db)):
   candidate = db.query(models.Candidate).filter(models.Candidate.id == candidate_id).first()
   db.delete(candidate)
   db.commit()
   return {"message":"Candidate deleted"}
   if not candidate:
    return {"error": "Not found"}