from langgraph.prebuilt import create_react_agent
from contextlib import asynccontextmanager
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

llm = ChatOpenAI(model="gpt-4o-mini")

# Create and yield the compiled agent
agent = create_react_agent(
    model=llm,
    tools=[get_weather],
    prompt="You are a helpful assistant that can get the weather for a given city"
)

