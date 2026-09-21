from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import ResearchReport
from app.schemas.research import ResearchRequest, ResearchResponse

from app.services.company_data import CompanyDataService
from app.services.company_resolver import CompanyResolver
from app.services.news_service import NewsService
from app.services.llm_service import LLMService


router = APIRouter(
    prefix="/research",
    tags=["Research"],
)


@router.post(
    "",
    response_model=ResearchResponse,
)
async def create_research(
    request: ResearchRequest,
    db: Session = Depends(get_db),
):

    # -----------------------------------
    # 1. Resolve company name → ticker
    # -----------------------------------

    resolver = CompanyResolver()

    try:

        ticker = resolver.resolve(
            request.company_name
        )

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error),
        )


    # -----------------------------------
    # 2. Get company information
    # -----------------------------------

    company_service = CompanyDataService()

    try:

        company_data = await company_service.get_company(
            ticker
        )

    except ValueError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error),
        )


    # -----------------------------------
    # 3. Get recent news
    # -----------------------------------

    news_service = NewsService()

    try:

        articles = await news_service.search_news(
            request.company_name
        )

    except ValueError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error),
        )


    # -----------------------------------
    # 4. Generate AI research report
    # -----------------------------------

    llm_service = LLMService()

    try:

        report_content = await llm_service.generate_research(
            company_data=company_data,
            articles=articles,
        )

    except Exception as error:

        raise HTTPException(
            status_code=502,
            detail=f"LLM generation failed: {str(error)}",
        )


    # -----------------------------------
    # 5. Save report
    # -----------------------------------

    company_name = company_data.get(
        "Name",
        request.company_name,
    )

    report = ResearchReport(

        company_name=company_name,

        report_content=report_content,

        # Temporary until JWT authentication
        user_id=1,
    )

    db.add(report)

    db.commit()

    db.refresh(report)


    # -----------------------------------
    # 6. Return response
    # -----------------------------------

    return report