from fastapi import APIRouter
from schemas.research_schema import ResearchRequest
from services.research_service import run_research

router = APIRouter()


@router.post("/research")

def research(request: ResearchRequest):

    report = run_research(request.topic)

    return {"report": report}