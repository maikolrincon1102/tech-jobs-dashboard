from fastapi import APIRouter
from app.api import jobs

router = APIRouter(prefix="/api", tags=["api"])
router.include_router(jobs.router)
