from langgraph.graph import START, END, StateGraph

from graph.state import ResearchState

from agents.planner_agent import planner_node
from agents.search_agent import search_node
from agents.reader_agent import reader_node
from agents.insight_agent import insight_node
from agents.fact_checker_agent import fact_checker_node
from agents.report_agent import report_node


def build_graph():

    graph = StateGraph(ResearchState)

    graph.add_node("planner", planner_node)
    graph.add_node("search", search_node)
    graph.add_node("reader", reader_node)
    graph.add_node("insight", insight_node)
    graph.add_node("fact_checker", fact_checker_node)
    graph.add_node("report", report_node)

    graph.add_edge(START, "planner")
    graph.add_edge("planner", "search")
    graph.add_edge("search", "reader")
    graph.add_edge("reader", "insight")
    graph.add_edge("insight", "fact_checker")
    graph.add_edge("fact_checker", "report")
    graph.add_edge("report", END)

    return graph.compile()