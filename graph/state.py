from typing import TypedDict, List


class ResearchState(TypedDict):

    topic: str
    research_questions: List[str]
    urls: List[str]
    articles: List[str]
    insights: List[str]
    verified_insights: List[str]
    final_report: str