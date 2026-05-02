# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install google-adk
```

## Running Agents

Each agent is run from the project root using the Google ADK CLI, passing the agent folder name:

```bash
# Interactive terminal chat
adk run school_agent
adk run travel_planner_agent

# Browser-based UI (runs all agents)
adk web
```

Each agent folder has its own `.env` file — set `GOOGLE_API_KEY` and `GOOGLE_GENAI_USE_VERTEXAI=0` before running.

## Architecture

This repo contains two independent Google ADK agent projects, each structured as a Python package. The ADK CLI looks for `root_agent` exported from the top-level `agent.py` of each project.

**`school_agent/`** — A multi-agent school coordinator using `gemini-2.0-flash`. The root agent routes student questions to 6 subject teacher sub-agents: English, Maths, Science, History, Geography, and Computer Science.

**`travel_planner_agent/`** — A multi-agent travel assistant using `gemini-2.5-flash` with a root router that delegates to two sub-agents:
- `travel_agent/` — trip planning, flights, hotels (LLM-only)
- `weather_agent/` — current weather via a custom `get_weather` tool calling Open-Meteo API (no API key required); hardcoded to London, Paris, New York

## Package structure convention

Sub-agents are plain Python packages (folder + `__init__.py` + `agent.py`). Each `__init__.py` must explicitly export the agent variable so the root agent's imports work:

```python
# sub_agent/__init__.py
from .agent import my_agent  # not: from . import agent
```

Sub-agents are wired into the root agent via `sub_agents=[...]` parameter.
