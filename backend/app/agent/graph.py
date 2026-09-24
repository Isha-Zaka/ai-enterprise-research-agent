from langgraph.graph import END, START, StateGraph

from app.agent.nodes import (
    collect_company,
    collect_news,
    collect_web_search,
    generate_report,
    research_planner,
)

from app.agent.state import ResearchState


def route_after_planner(
    state: ResearchState,
):

    sources = state.get(
        "required_sources",
        [],
    )

    if "company" in sources:
        return "collect_company"

    if "news" in sources:
        return "collect_news"

    if "search" in sources:
        return "collect_web_search"

    return "generate_report"


def route_after_company(
    state: ResearchState,
):

    sources = state.get(
        "required_sources",
        [],
    )

    if "news" in sources:
        return "collect_news"

    if "search" in sources:
        return "collect_web_search"

    return "generate_report"


def route_after_news(
    state: ResearchState,
):

    sources = state.get(
        "required_sources",
        [],
    )

    if "search" in sources:
        return "collect_web_search"

    return "generate_report"


def build_research_graph():

    graph = StateGraph(
        ResearchState
    )

    # Nodes

    graph.add_node(
        "research_planner",
        research_planner,
    )

    graph.add_node(
        "collect_company",
        collect_company,
    )

    graph.add_node(
        "collect_news",
        collect_news,
    )

    graph.add_node(
        "collect_web_search",
        collect_web_search,
    )

    graph.add_node(
        "generate_report",
        generate_report,
    )

    # START → Planner

    graph.add_edge(
        START,
        "research_planner",
    )

    # Planner → first tool

    graph.add_conditional_edges(
        "research_planner",
        route_after_planner,
        {
            "collect_company": "collect_company",
            "collect_news": "collect_news",
            "collect_web_search": "collect_web_search",
            "generate_report": "generate_report",
        },
    )

    # Company → next tool

    graph.add_conditional_edges(
        "collect_company",
        route_after_company,
        {
            "collect_news": "collect_news",
            "collect_web_search": "collect_web_search",
            "generate_report": "generate_report",
        },
    )

    # News → next tool

    graph.add_conditional_edges(
        "collect_news",
        route_after_news,
        {
            "collect_web_search": "collect_web_search",
            "generate_report": "generate_report",
        },
    )

    # Search → Report

    graph.add_edge(
        "collect_web_search",
        "generate_report",
    )

    # Report → END

    graph.add_edge(
        "generate_report",
        END,
    )

    return graph.compile()