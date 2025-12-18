# Agent Template (Multi-Agent Supervisor)

This is a **Multi-Agent** LangGraph template using the **Supervisor Pattern**.

## Architecture
- **`main.py`**: The Supervisor (Orchestrator) graph entry point.
- **`src/`**: Source code.
  - **`src/agents/`**: specialized sub-agents and supervisor logic.
    - `supervisor.py`: Supervisor agent logic.
    - `chatbot.py`: General chat/search agent.
    - `weather_agent.py`: Weather query agent.
  - **`src/tools/`**: Tool definitions.
  - **`src/models/`**: Model configuration.
  - **`src/prompts/`**: System prompts.

## Setup
1. Copy this folder to your new project location.
2. Fill in the `.env` file with your API keys.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running
To start the LangGraph development server:
```bash
langgraph dev
```
> **Note**: In the LangGraph Studio UI, select the **`agent`** graph from the dropdown if not selected automatically.

