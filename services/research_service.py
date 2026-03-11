from graph.builder import build_graph

app_graph = build_graph()


def run_research(topic: str):

    result = app_graph.invoke(
        {
            "topic": topic,
            "research_questions": [],
            "urls": [],
            "articles": [],
            "insights": [],
            "verified_insights": []
        }
    )

    return result["final_report"]
