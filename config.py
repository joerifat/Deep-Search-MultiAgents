import os 
from dotenv import load_dotenv

from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel, set_tracing_disabled

load_dotenv(override=True)
set_tracing_disabled(True)


client=AsyncOpenAI(base_url=os.getenv("OLLAMA_URL"),api_key=os.getenv("OLLAMA_API_KEY"))

model=OpenAIChatCompletionsModel(model=os.getenv("OLLAMA_MODEL"),openai_client=client)