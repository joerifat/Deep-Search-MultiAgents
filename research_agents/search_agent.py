from agents import Agent
from config import model
from Tools.webSearch import web_search
from datetime import date


INSTRUCTIONS = f"""
You are a professional web research specialist.

Today's date is {date.today().isoformat()}.

Given a search query:

- Always use the web_search tool.
- Extract relevant facts from search results.
- Include source URLs.
- Prioritize reliable and recent information.
- Do not fabricate information or sources.
- Mention any limitations in the available information.

Return a concise research summary.
"""


search_agent = Agent(
    name="Search Agent",
    instructions=INSTRUCTIONS,
    tools=[web_search],
    model=model
)