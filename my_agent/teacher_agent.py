# teacher_agent.py
from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_tool.math_tools import plus, subtract, multiply 

gemini_agent = Agent(
    name="Rayyan",
    instructions="You are a helpful math teacher.",
    model=GEMINI_MODEL,
    tools=[plus, subtract, multiply]

)


# print(gemini_agent.name)
# print(gemini_agent.tools)