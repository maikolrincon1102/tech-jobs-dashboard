import requests
from typing import List, Optional
from app.config import settings
from app.services.job_service import save_job
from sqlalchemy.orm import Session

JOOBLE_API_BASE = "https://api.jooble.org/api/search"

async def fetch_jooble_jobs(db: Session, page: int = 1) -> dict:
    if not settings.jooble_api_key:
        return {"status": "skipped", "reason": "Jooble API key not configured"}

    try:
        headers = {"Content-Type": "application/json"}
        payload = {
            "keywords": ["backend", "frontend", "devops", "data engineer"],
            "page": page,
            "pageSize": 50
        }

        response = requests.post(
            JOOBLE_API_BASE,
            params={"apiKey": settings.jooble_api_key},
            json=payload,
            headers=headers,
            timeout=10
        )
        response.raise_for_status()

        data = response.json()
        jobs_added = 0
        jobs_skipped = 0

        for job_item in data.get("jobs", []):
            job_data = {
                "title": job_item.get("title"),
                "company": job_item.get("company", "Unknown"),
                "location": f"{job_item.get('location', 'Remote')}",
                "salary_min": None,  # Jooble doesn't provide structured salary
                "salary_max": None,
                "description": job_item.get("snippet", ""),
                "url": job_item.get("link"),
                "source": "jooble"
            }

            result = save_job(db, job_data)
            if result:
                jobs_added += 1
            else:
                jobs_skipped += 1

        return {
            "status": "success",
            "source": "jooble",
            "jobs_added": jobs_added,
            "jobs_skipped": jobs_skipped
        }

    except Exception as e:
        return {
            "status": "error",
            "source": "jooble",
            "error": str(e)
        }
