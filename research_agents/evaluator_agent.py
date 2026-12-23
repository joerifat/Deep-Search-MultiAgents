from agents import Agent
from pydantic import BaseModel, Field
from config import model


INSTRUCTIONS = """
You are a strict research quality evaluator.

Evaluate the report against the original research question
and the collected research findings.

Check:
- Relevance
- Completeness
- Factual consistency with the research findings
- Source attribution
- Clarity and organization

Approve only if the report meets the required quality.
Provide actionable feedback when improvements are needed.
"""


class EvaluationResult(BaseModel):
    approved: bool

    score: int = Field(
        description="Quality score from 0 to 100"
    )

    feedback: str

    missing_information: list[str]


evaluator_agent = Agent(
    name="Evaluator Agent",
    instructions=INSTRUCTIONS,
    model=model,
    output_type=EvaluationResult
)