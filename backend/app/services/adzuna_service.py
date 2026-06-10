import requests
from typing import List, Optional
from app.config import settings
from app.services.job_service import save_job
from sqlalchemy.orm import Session

ADZUNA_API_BASE = "https://api.adzuna.com/v1/api/jobs"

async def fetch_adzuna_jobs(db: Session, page: int = 1) -> dict:
    if not settings.adzuna_api_id or not settings.adzuna_api_key:
        return {"status": "skipped", "reason": "Adzuna API credentials not configured"}

    try:
        url = f"{ADZUNA_API_BASE}/gb/search/{page}"
        params = {
            "app_id": settings.adzuna_api_id,
            "app_key": settings.adzuna_api_key,
            "what": "technology",  # Tech jobs only
            "sort_by": "date",
            "results_per_page": 50
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        jobs_added = 0
        jobs_skipped = 0

        for job_item in data.get("results", []):
            job_data = {
                "title": job_item.get("title"),
                "company": job_item.get("company").get("display_name", "Unknown"),
                "location": f"{job_item.get('location').get('display_name', 'Remote')}",
                "salary_min": job_item.get("salary_min"),
                "salary_max": job_item.get("salary_max"),
                "description": job_item.get("description", ""),
                "url": job_item.get("redirect_url"),
                "source": "adzuna"
            }

            result = save_job(db, job_data)
            if result:
                jobs_added += 1
            else:
                jobs_skipped += 1

        return {
            "status": "success",
            "source": "adzuna",
            "jobs_added": jobs_added,
            "jobs_skipped": jobs_skipped
        }

    except Exception as e:
        return {
            "status": "error",
            "source": "adzuna",
            "error": str(e)
        }
