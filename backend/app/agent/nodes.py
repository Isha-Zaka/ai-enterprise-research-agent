from app.agent.state import ResearchState

from app.services.company_data import CompanyDataService
from app.services.company_resolver import CompanyResolver
from app.services.news_service import NewsService
from app.services.llm_service import LLMService
from app.agent.state import ResearchState
from app.agent.plan import ResearchPlan

async def research_planner(
    state: ResearchState,
) -> ResearchState:

    company_name = state["company_name"]

    llm_service = LLMService()

    prompt = f"""
You are a research planning agent.

The user wants an enterprise research brief about:

{company_name}

Decide which information sources are required.

Available sources:

1. company
   - Company profile
   - Sector
   - Industry
   - Description
   - Financial/company fundamentals

2. news
   - Recent developments
   - Recent announcements
   - Market/business signals

3. search
   - General web information
   - Competitors
   - Industry information
   - Other publicly available information

For a normal comprehensive company research request,
return all three.

Return ONLY a comma-separated list.

Example:

company,news,search
"""

    response = await llm_service.llm.ainvoke(
        prompt
    )

    raw_sources = response.content.strip().lower()

    sources = [
        source.strip()
        for source in raw_sources.split(",")
        if source.strip()
    ]

    valid_sources = {
        "company",
        "news",
        "search",
    }

    sources = [
        source
        for source in sources
        if source in valid_sources
    ]

    if not sources:
        sources = [
            "company",
            "news",
        ]

    return {
        **state,
        "required_sources": sources,
    }


async def collect_company(
    state: ResearchState,
) -> ResearchState:

    errors = list(
        state.get("errors", [])
    )

    try:

        resolver = CompanyResolver()

        ticker = resolver.resolve(
            state["company_name"]
        )

        company_service = CompanyDataService()

        company_data = await company_service.get_company(
            ticker
        )

        return {
            **state,
            "ticker": ticker,
            "company_data": company_data,
            "errors": errors,
        }

    except Exception as error:

        errors.append(
            f"Company data collection failed: {error}"
        )

        return {
            **state,
            "errors": errors,
        }


async def collect_news(
    state: ResearchState,
) -> ResearchState:

    news_service = NewsService()

    articles = await news_service.search_news(
        state["company_name"]
    )

    return {
        **state,
        "articles": articles,
    }


async def generate_report(
    state: ResearchState,
) -> ResearchState:

    llm_service = LLMService()

    report = await llm_service.generate_research(
        company_data=state.get(
            "company_data",
            {},
        ),
        articles=state.get(
            "articles",
            [],
        ),
    )

    return {
        **state,
        "report": report,
    }


async def collect_web_search(
    state: ResearchState,
) -> ResearchState:

    errors = list(
        state.get("errors", [])
    )

    try:

        search_service = WebSearchService()

        query = (
            f"{state['company_name']} "
            "latest business developments "
            "technology competitors industry"
        )

        results = await search_service.search(
            query
        )

        return {
            **state,
            "search_results": results,
            "errors": errors,
        }

    except Exception as error:

        errors.append(
            f"Web search failed: {error}"
        )

        return {
            **state,
            "search_results": [],
            "errors": errors,
        }

    