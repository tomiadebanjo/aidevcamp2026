# AI DevCamp 2026

Google ADK agent projects built during AI DevCamp 2026.

## Projects

| Project | Description |
|---|---|
| `school_agent/` | Multi-agent school coordinator that routes questions to subject teacher agents |
| `travel_planner_agent/` | Multi-agent travel assistant with travel planning and weather sub-agents |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install google-adk
```

## Running

```bash
adk run school_agent
adk run travel_planner_agent
```

Each project has its own `.env` file — add your `GOOGLE_API_KEY` before running.
