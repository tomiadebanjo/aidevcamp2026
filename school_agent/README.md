# School Agent

A multi-agent school coordinator built with Google ADK. Routes student questions to the appropriate subject teacher.

## Architecture

```
root_agent (School Coordinator)
├── english_teacher_agent
├── maths_teacher_agent
├── science_teacher_agent
├── history_teacher_agent
├── geography_teacher_agent
└── computer_science_teacher_agent
```

The root agent identifies the subject of the question and delegates to the correct sub-agent.

## Setup

Add your API key to `.env`:
```
GOOGLE_GENAI_USE_VERTEXAI=0
GOOGLE_API_KEY=your_key_here
```

## Running

```bash
adk run school_agent
```

## Example queries

- "What is photosynthesis?" → science_teacher_agent
- "Solve 2x + 5 = 11" → maths_teacher_agent
- "Explain the causes of World War 1" → history_teacher_agent
