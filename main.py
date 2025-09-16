import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.yfinance import YFinanceTools
import gymnasium as gym

load_dotenv()

agent = Agent(
    model=Gemini(   
        id=os.getenv("DEFAULT_MODEL"),
        api_key=os.getenv("GOOGLE_API_KEY"),
    ),
    tools=[YFinanceTools()],
)

agent.print_response("What is the stock price of Apple?", stream=True)