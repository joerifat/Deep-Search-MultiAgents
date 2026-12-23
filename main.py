import asyncio
from agents import Agent, Runner
from config import model


async def main():
    agent = Agent(
        name="Test Agent",
        instructions="You are a helpful assistant.",
        model=model
    )

    result = await Runner.run(agent, "Explain Agentic AI in one sentence.")

    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())