import requests
from bs4 import BeautifulSoup
from typing import List, Optional
from app.services.job_service import save_job
from sqlalchemy.orm import Session

ARBEITNOW_API = "https://api.arbeitnow.com/api/job-board-api/jobs"

async def fetch_arbeitnow_jobs(db: Session) -> dict:
    try:
        response = requests.get(ARBEITNOW_API, timeout=10)
        response.raise_for_status()

        data = response.json()
        jobs_added = 0
        jobs_skipped = 0

        for job_item in data.get("data", []):
            job_data = {
                "title": job_item.get("title"),
                "company": job_item.get("company_name", "Unknown"),
                "location": f"{job_item.get('location', 'Remote')}",
                "salary_min": None,
                "salary_max": None,
                "description": job_item.get("description", ""),
                "url": job_item.get("url"),
                "source": "arbeitnow"
            }

            result = save_job(db, job_data)
            if result:
                jobs_added += 1
            else:
                jobs_skipped += 1

        return {
            "status": "success",
            "source": "arbeitnow",
            "jobs_added": jobs_added,
            "jobs_skipped": jobs_skipped
        }

    except Exception as e:
        return {
            "status": "error",
            "source": "arbeitnow",
            "error": str(e)
        }
