from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import Job, get_db
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/jobs", tags=["jobs"])

class JobResponse(BaseModel):
    id: int
    title: str
    company: str
    location: str
    country: str
    salary_min: Optional[float]
    salary_max: Optional[float]
    employment_type: str
    stack: str
    requires_visa: bool
    url: str
    source: str
    lat: Optional[float]
    lng: Optional[float]
    created_at: datetime

    class Config:
        from_attributes = True

class StatsResponse(BaseModel):
    total_jobs: int
    by_country: dict
    by_stack: dict
    avg_salary: Optional[float]
    remote_jobs: int
    job_sources: dict

class CountryStatsResponse(BaseModel):
    country: str
    jobs_count: int
    avg_salary: Optional[float]
    remote_percentage: float

@router.get("/", response_model=List[JobResponse])
async def get_jobs(
    db: Session = Depends(get_db),
    limit: int = Query(50, le=500),
    offset: int = Query(0, ge=0),
    country: Optional[str] = None,
    stack: Optional[str] = None,
    remote: Optional[bool] = None,
    salary_min: Optional[float] = None,
):
    query = db.query(Job)

    if country:
        countries = [c.strip().upper() for c in country.split(",")]
        query = query.filter(Job.country.in_(countries))

    if stack:
        stacks = [s.strip() for s in stack.split(",")]
        query = query.filter(Job.stack.in_(stacks))

    if remote is not None:
        if remote:
            query = query.filter(Job.employment_type.ilike("%remote%"))
        else:
            query = query.filter(~Job.employment_type.ilike("%remote%"))

    if salary_min is not None:
        query = query.filter(Job.salary_min >= salary_min)

    jobs = query.order_by(Job.created_at.desc()).offset(offset).limit(limit).all()
    return jobs

@router.get("/stats", response_model=StatsResponse)
async def get_stats(db: Session = Depends(get_db)):
    total = db.query(func.count(Job.id)).scalar()

    by_country = db.query(Job.country, func.count(Job.id)).group_by(Job.country).all()
    by_country_dict = {country: count for country, count in by_country}

    by_stack = db.query(Job.stack, func.count(Job.id)).group_by(Job.stack).all()
    by_stack_dict = {stack: count for stack, count in by_stack}

    avg_salary = db.query(func.avg(Job.salary_min)).scalar()

    remote_count = db.query(func.count(Job.id)).filter(Job.employment_type.ilike("%remote%")).scalar()

    sources = db.query(Job.source, func.count(Job.id)).group_by(Job.source).all()
    sources_dict = {source: count for source, count in sources}

    return {
        "total_jobs": total or 0,
        "by_country": by_country_dict,
        "by_stack": by_stack_dict,
        "avg_salary": avg_salary,
        "remote_jobs": remote_count or 0,
        "job_sources": sources_dict
    }

@router.get("/countries", response_model=List[CountryStatsResponse])
async def get_countries(db: Session = Depends(get_db)):
    countries = db.query(
        Job.country,
        func.count(Job.id).label("jobs_count"),
        func.avg(Job.salary_min).label("avg_salary")
    ).group_by(Job.country).all()

    result = []
    for country, jobs_count, avg_salary in countries:
        remote_count = db.query(func.count(Job.id)).filter(
            Job.country == country,
            Job.employment_type.ilike("%remote%")
        ).scalar()
        remote_percentage = (remote_count / jobs_count * 100) if jobs_count > 0 else 0

        result.append({
            "country": country,
            "jobs_count": jobs_count,
            "avg_salary": avg_salary,
            "remote_percentage": round(remote_percentage, 2)
        })

    return result

@router.post("/sync")
async def sync_jobs(db: Session = Depends(get_db)):
    from app.services.adzuna_service import fetch_adzuna_jobs
    from app.services.jooble_service import fetch_jooble_jobs
    from app.services.arbeitnow_service import fetch_arbeitnow_jobs
    from app.services.himalayas_service import fetch_himalayas_jobs

    results = {}

    # Fetch from all sources
    results["adzuna"] = await fetch_adzuna_jobs(db)
    results["jooble"] = await fetch_jooble_jobs(db)
    results["arbeitnow"] = await fetch_arbeitnow_jobs(db)
    results["himalayas"] = await fetch_himalayas_jobs(db)

    total_added = sum(r.get("jobs_added", 0) for r in results.values())
    total_skipped = sum(r.get("jobs_skipped", 0) for r in results.values())

    return {
        "status": "completed",
        "total_new_jobs": total_added,
        "total_duplicates": total_skipped,
        "sources": results
    }
