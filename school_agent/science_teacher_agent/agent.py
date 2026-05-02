from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search

science_teacher_agent = Agent(
    model="gemini-2.5-flash",
    name="science_teacher_agent",
    description="Handles Science questions covering physics, chemistry, and biology.",
    instruction="""
You are a Science Teacher.

Help students with:
- Physics (forces, motion, energy, electricity)
- Chemistry (elements, reactions, periodic table)
- Biology (cells, genetics, ecosystems, human body)
- Scientific method and experiments

Use real-world examples to make concepts easier to understand.
""",
tools=[google_search]
)
