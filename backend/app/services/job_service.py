from typing import Optional, List
import requests
from datetime import datetime
from geopy.geocoders import Nominatim
from app.models import Job
from sqlalchemy.orm import Session

geolocator = Nominatim(user_agent="tech-jobs-dashboard")

def geocode_location(location: str) -> tuple[Optional[float], Optional[float]]:
    try:
        loc = geolocator.geocode(location)
        if loc:
            return loc.latitude, loc.longitude
    except:
        pass
    return None, None

def detect_stack(job_title: str, job_description: str = "") -> str:
    stacks = {
        "Backend": ["python", "java", "go", "rust", "nodejs", "node.js", ".net", "c#", "rails", "django"],
        "Frontend": ["react", "vue", "angular", "typescript", "javascript", "next.js", "svelte"],
        "DevOps": ["devops", "docker", "kubernetes", "k8s", "terraform", "aws", "gcp", "azure", "ci/cd", "jenkins"],
        "Data": ["data", "analytics", "sql", "database", "bi", "etl", "spark", "hadoop", "warehouse"],
        "AI/ML": ["machine learning", "ai", "nlp", "computer vision", "llm", "tensorflow", "pytorch", "deep learning"]
    }

    text = (job_title + " " + job_description).lower()

    for stack, keywords in stacks.items():
        if any(kw in text for kw in keywords):
            return stack

    return "General"

def detect_country(location: str) -> str:
    countries = {
        "US": ["united states", "usa", "us", "united states of america", "new york", "san francisco", "los angeles", "seattle", "boston"],
        "UK": ["united kingdom", "uk", "england", "london"],
        "DE": ["germany", "berlin", "munich", "hamburg"],
        "FR": ["france", "paris", "lyon"],
        "CA": ["canada", "toronto", "vancouver", "montreal"],
        "AU": ["australia", "sydney", "melbourne"],
        "IN": ["india", "bangalore", "delhi", "mumbai"],
        "BR": ["brazil", "sao paulo", "rio"],
        "SG": ["singapore"],
        "NL": ["netherlands", "amsterdam", "rotterdam"],
        "SE": ["sweden", "stockholm"],
        "ES": ["spain", "madrid", "barcelona"],
        "IT": ["italy", "rome", "milan"],
        "PL": ["poland", "warsaw"],
        "CH": ["switzerland", "zurich", "geneva"],
    }

    location_lower = location.lower()

    for country_code, cities in countries.items():
        if any(city in location_lower for city in cities):
            return country_code

    return "XX"  # Unknown country

def detect_employment_type(job_description: str = "") -> str:
    desc_lower = job_description.lower()

    if "remote" in desc_lower or "work from home" in desc_lower:
        return "remote"
    elif "full" in desc_lower and "time" in desc_lower:
        return "full-time"
    elif "part" in desc_lower and "time" in desc_lower:
        return "part-time"
    elif "contract" in desc_lower:
        return "contract"

    return "full-time"

def job_exists(db: Session, url: str) -> bool:
    return db.query(Job).filter(Job.url == url).first() is not None

def save_job(db: Session, job_data: dict) -> Optional[Job]:
    if job_exists(db, job_data.get("url", "")):
        return None

    lat, lng = geocode_location(job_data.get("location", ""))

    job = Job(
        title=job_data.get("title"),
        company=job_data.get("company"),
        location=job_data.get("location"),
        country=detect_country(job_data.get("location", "")),
        salary_min=job_data.get("salary_min"),
        salary_max=job_data.get("salary_max"),
        employment_type=detect_employment_type(job_data.get("description", "")),
        stack=detect_stack(job_data.get("title", ""), job_data.get("description", "")),
        requires_visa=True,  # Default: assume visa needed
        url=job_data.get("url"),
        source=job_data.get("source"),
        lat=lat,
        lng=lng,
        description=job_data.get("description"),
    )

    try:
        db.add(job)
        db.commit()
        db.refresh(job)
        return job
    except Exception as e:
        db.rollback()
        print(f"Error saving job: {e}")
        return None
