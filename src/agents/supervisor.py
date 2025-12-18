from typing import Literal, TypedDict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

from src.models.openai import model
from src.prompts.supervisor import SUPERVISOR_PROMPT

# Define State (Shared across the graph)
class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    next: str

# Supervisor Node Logic
def supervisor_node(state: AgentState):
    messages = state["messages"]
    
    # In a real scenario, we might want to direct the LLM more specifically 
    # or use structured output to ensure it matches the node names exactly.
    response = model.invoke(
        [
            {"role": "system", "content": SUPERVISOR_PROMPT},
            *messages
        ]
    )
    
    text = response.content.lower()
    
    # Heuristic routing based on LLM output
    # This logic matches the node names defined in main.py
    if "weather" in text or "天气" in text:
        target = "Weather"
    else:
        target = "Chatbot"
        
    return {"next": target}

# Edge routing function
def route_supervisor(state: AgentState) -> Literal["Chatbot", "Weather", "__end__"]:
    return state["next"]
