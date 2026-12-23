from agents import Agent
from pydantic import BaseModel, Field
from config import model


INSTRUCTIONS = """
You are a senior research analyst and report writer.

Given a research topic and collected research findings,
produce a comprehensive and well-organized report.

- Use Markdown formatting.
- Include an introduction, key findings, and conclusion.
- Support factual claims with source citations.
- Do not invent facts or references.
- Identify gaps in the available research.
- Follow any evaluation feedback provided.
"""


class ReportData(BaseModel):
    title: str = Field(description="Title of the research report")

    short_summary: str = Field(
        description="Executive summary of the report"
    )

    markdown_report: str = Field(
        description="Detailed research report in Markdown"
    )

    sources: list[str] = Field(
        description="Source URLs used in the report"
    )

    follow_up_questions: list[str] = Field(
        description="Suggested questions for further research"
    )


writer_agent = Agent(
    name="Writer Agent",
    instructions=INSTRUCTIONS,
    model=model,
    output_type=ReportData
)