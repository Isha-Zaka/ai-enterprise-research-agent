from langchain_groq import ChatGroq

from app.config import settings


class LLMService:

    def __init__(self):

        self.llm = ChatGroq(
            api_key=settings.groq_api_key,
            model="openai/gpt-oss-20b",
            temperature=0,
        )

    async def generate_research(
        self,
        company_data: dict,
        articles: list[dict],
    ) -> str:

        company_name = company_data.get(
            "Name",
            "Unknown"
        )

        symbol = company_data.get(
            "Symbol",
            "Unknown"
        )

        sector = company_data.get(
            "Sector",
            "Unknown"
        )

        industry = company_data.get(
            "Industry",
            "Unknown"
        )

        description = company_data.get(
            "Description",
            "No description available."
        )

        news_text = ""

        for index, article in enumerate(
            articles,
            start=1
        ):

            title = article.get(
                "title",
                "No title"
            )

            source = article.get(
                "source",
                {}
            ).get(
                "name",
                "Unknown"
            )

            published_at = article.get(
                "publishedAt",
                "Unknown"
            )

            url = article.get(
                "url",
                ""
            )

            news_text += f"""
Article {index}
Title: {title}
Source: {source}
Published: {published_at}
URL: {url}
"""


        prompt = f"""
You are an enterprise research analyst.

Analyze the following evidence about a company.

IMPORTANT RULES:

1. Use only the information provided below.
2. Do not invent facts.
3. Clearly state when evidence is insufficient.
4. Separate facts from analysis.
5. Do not claim that an opportunity is certain.
6. Keep the report concise and useful for a sales/research team.

COMPANY INFORMATION

Company: {company_name}
Symbol: {symbol}
Sector: {sector}
Industry: {industry}

Description:
{description}


RECENT NEWS

{news_text}


Produce a research brief with these sections:

1. Executive Summary
2. Company Overview
3. Recent Developments
4. Business Signals
5. Potential Customer Pain Points
6. Potential Opportunities
7. Risks and Unknowns
8. Recommended Next Actions

For important claims, reference the supplied article source or company data.
"""


        response = await self.llm.ainvoke(
            prompt
        )

        return response.content