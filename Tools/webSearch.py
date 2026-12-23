from agents import function_tool
from ddgs import DDGS
import asyncio


@function_tool
async def web_search(query: str) -> list[dict]:
    """Search the web for relevant information and source URLs."""

    def search():
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=5)

            return [
                {
                    "title": item["title"],
                    "url": item["href"],
                    "snippet": item["body"]
                }
                for item in results
            ]

    return await asyncio.to_thread(search)