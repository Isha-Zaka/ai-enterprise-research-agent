import asyncio

from app.agent.graph import build_research_graph


async def main():

    graph = build_research_graph()

    initial_state = {
        "company_name": "NVIDIA",
        "errors": [],
    }

    result = await graph.ainvoke(
        initial_state
    )

    print("\n")
    print("=" * 60)
    print("AGENT RESULT")
    print("=" * 60)

    print("\nCompany:")
    print(
        result.get("company_name")
    )

    print("\nTicker:")
    print(
        result.get("ticker")
    )

    print("\nArticles:")
    print(
        len(result.get("articles", []))
    )

    print("\nReport:")
    print(
        result.get("report")
    )

    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
    


# new code

import asyncio

from app.agent.graph import build_research_graph


async def main():

    graph = build_research_graph()

    initial_state = {
        "company_name": "NVIDIA",
        "errors": [],
    }

    result = await graph.ainvoke(
        initial_state
    )

    print("\n")
    print("=" * 70)
    print("AGENT RESULT")
    print("=" * 70)

    print("\nCompany:")
    print(
        result.get("company_name")
    )

    print("\nTicker:")
    print(
        result.get("ticker")
    )

    print("\nRequired Sources:")
    print(
        result.get("required_sources")
    )

    print("\nArticles:")
    print(
        len(
            result.get(
                "articles",
                [],
            )
        )
    )

    print("\nReport:")
    print(
        result.get("report")
    )

    print("=" * 70)


if __name__ == "__main__":
    asyncio.run(main())    