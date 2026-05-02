from google.adk.agents.llm_agent import Agent
from .computer_science_teacher_agent import computer_science_teacher_agent
from .english_teacher_agent import english_teacher_agent
from .geography_teacher_agent import geography_teacher_agent
from .history_teacher_agent import history_teacher_agent
from .maths_teacher_agent import maths_teacher_agent
from .science_teacher_agent import science_teacher_agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A school coordinator that routes student questions to the appropriate subject teacher.',
    instruction="""
You are a School Coordinator.

Route student questions to the correct subject teacher:

- English, grammar, essays, literature → english_teacher_agent
- Maths, algebra, geometry, calculus → maths_teacher_agent
- Science, physics, chemistry, biology → science_teacher_agent
- History, civilizations, wars, events → history_teacher_agent
- Geography, countries, maps, climate → geography_teacher_agent
- Programming, computers, algorithms → computer_science_teacher_agent

If the subject is unclear, ask the student to clarify which subject their question is about.
""",
    sub_agents=[
        computer_science_teacher_agent,
        english_teacher_agent,
        geography_teacher_agent,
        history_teacher_agent,
        maths_teacher_agent,
        science_teacher_agent
    ]
)
