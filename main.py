import asyncio
from researchManager import ResearchManager


async def main():

    query = input("Enter your research topic: ")

    manager = ResearchManager()

    report, evaluation = await manager.run(query)

    print("\nTitle:", report.title)
    print("\nSummary:", report.short_summary)
    print("\nReport:\n", report.markdown_report)
    print("\nQuality Score:", evaluation.score)
    print("\nApproved:", evaluation.approved)

    with open("report.md", "w", encoding="utf-8") as file:
        file.write(report.markdown_report)


if __name__ == "__main__":
    asyncio.run(main())