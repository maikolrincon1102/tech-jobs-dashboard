import requests
from bs4 import BeautifulSoup
from typing import List, Optional
from app.services.job_service import save_job
from sqlalchemy.orm import Session

HIMALAYAS_URL = "https://himalayas.app/jobs"

async def fetch_himalayas_jobs(db: Session) -> dict:
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(HIMALAYAS_URL, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")
        jobs_added = 0
        jobs_skipped = 0

        # Note: Web scraping requires maintaining selectors as site structure changes
        job_cards = soup.find_all("div", class_="job-card")

        for card in job_cards:
            try:
                title = card.find("h3", class_="job-title")
                company = card.find("span", class_="company-name")
                location = card.find("span", class_="location")
                link = card.find("a", class_="job-link")

                if not all([title, company, link]):
                    continue

                job_data = {
                    "title": title.get_text(strip=True),
                    "company": company.get_text(strip=True) if company else "Unknown",
                    "location": location.get_text(strip=True) if location else "Remote",
                    "salary_min": None,
                    "salary_max": None,
                    "description": "",
                    "url": link.get("href", ""),
                    "source": "himalayas"
                }

                result = save_job(db, job_data)
                if result:
                    jobs_added += 1
                else:
                    jobs_skipped += 1

            except Exception as e:
                continue

        return {
            "status": "success",
            "source": "himalayas",
            "jobs_added": jobs_added,
            "jobs_skipped": jobs_skipped
        }

    except Exception as e:
        return {
            "status": "error",
            "source": "himalayas",
            "error": str(e)
        }
