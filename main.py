from dotenv import load_dotenv
load_dotenv()

from langgraph.graph import StateGraph, START, END

# Import Agents and Logic
from src.agents.supervisor import supervisor_node, route_supervisor, AgentState
from src.agents.chatbot import chatbot_agent
from src.agents.weather_agent import weather_agent

# Define the graph
builder = StateGraph(AgentState)

# 1. Add Nodes
builder.add_node("supervisor", supervisor_node)
builder.add_node("Chatbot", chatbot_agent)
builder.add_node("Weather", weather_agent)

# 2. Add Edges
# Start -> Supervisor
builder.add_edge(START, "supervisor")

# Supervisor -> (Decision) -> Agent
builder.add_conditional_edges(
    "supervisor", 
    route_supervisor, 
    {
        "Chatbot": "Chatbot", 
        "Weather": "Weather", 
        "__end__": END
    }
)

# Agent -> END (Simplest flow: Single Turn)
# To enable multi-turn, you could route back to "supervisor" here.
builder.add_edge("Chatbot", END)
builder.add_edge("Weather", END)

# Compile
graph = builder.compile()
