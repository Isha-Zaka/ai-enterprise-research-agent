from typing import Any, TypedDict


class ResearchState(TypedDict, total=False):

    company_name: str

    ticker: str

    company_data: dict[str, Any]

    articles: list[dict[str, Any]]

    search_results: list[dict[str, Any]]

    report: str

    errors: list[str]

    required_sources: list[str]