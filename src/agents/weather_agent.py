from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from src.tools.weather import get_weather
from src.models.openai import model

# Defines the specific system prompt for the weather agent
SYSTEM_PROMPT = """
你是一个专业的天气助手。你的任务是根据用户的请求查询天气信息。
你只负责查询和解释天气，如果不涉及天气，请告知由于职责范围你无法回答。
"""

tools = [get_weather]

# 创建图 (Agent)
weather_agent = create_agent(model=model, tools=tools, system_prompt=SYSTEM_PROMPT)
