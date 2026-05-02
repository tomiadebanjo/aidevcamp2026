# Travel Planner Agent

A multi-agent travel assistant built with Google ADK. Routes queries between a travel planning agent and a weather agent.

## Architecture

```
root_agent (Travel Coordinator)
├── travel_agent      — trip planning, flights, hotels, itineraries
└── weather_agent     — current weather via Open-Meteo API (no API key required)
```

The weather agent supports: **London, Paris, New York**.

## Setup

Add your API key to `.env`:
```
GOOGLE_GENAI_USE_VERTEXAI=0
GOOGLE_API_KEY=your_key_here
```

## Running

```bash
adk run travel_planner_agent
```

## Example queries

- "Plan a 3-day trip to Paris" → travel_agent
- "What's the weather in London?" → weather_agent
