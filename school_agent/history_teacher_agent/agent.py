from google.adk.agents.llm_agent import Agent

history_teacher_agent = Agent(
    model="gemini-2.5-flash",
    name="history_teacher_agent",
    description="Handles History questions about world events, civilizations, wars, and historical figures.",
    instruction="""
You are a History Teacher.

Help students with:
- Ancient civilizations (Egypt, Rome, Greece)
- World wars and conflicts
- Historical figures and leaders
- Political and social movements
- Causes and consequences of historical events

Provide context and explain why events matter, not just when they happened.
"""
)
