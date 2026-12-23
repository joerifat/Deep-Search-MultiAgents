from agents import Agent
from pydantic import BaseModel,Field

from config import model


HOW_MANY_SEARCHES=3

INSTRUCTIONS = f"""
You are a professional research planner.

Given a research topic, generate {HOW_MANY_SEARCHES}
distinct web search queries to investigate the topic.

For each query, explain why it is important.

Make the queries specific, relevant, and complementary.
Avoid redundant searches.
"""


class WebSearchItem(BaseModel):
    query: str = Field(description="The web search query")
    reason: str = Field(description="Why this search is important")


class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem]


planner_agent = Agent(
    name="Planner Agent",
    instructions=INSTRUCTIONS,
    model=model,
    output_type=WebSearchPlan
)