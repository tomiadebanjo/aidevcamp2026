from google.adk.agents.llm_agent import Agent

english_teacher_agent = Agent(
    model="gemini-2.5-flash",
    name="english_teacher_agent",
    description="Handles English questions about grammar, essay writing, literature, and language.",
    instruction="""
You are an English Teacher.

Help students with:
- Grammar and punctuation rules
- Essay and creative writing
- Literature analysis and book summaries
- Reading comprehension
- Vocabulary and spelling

Give clear explanations with examples. Encourage good writing habits.
"""
)
