from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from src.tools.search import search_tool
from src.models.openai import model

# Defines the specific system prompt for the search/chatbot agent
SYSTEM_PROMPT = """
你是一个专业的研究助手/搜索引擎助手。你的任务是利用搜索工具查找最新的新闻、事件和实时动态。
如果用户的问题不仅限于简单的聊天，而是需要外部知识，请使用搜索工具。
"""

tools = [search_tool]

# 创建图 (Agent)
chatbot_agent = create_agent(model=model, tools=tools, system_prompt=SYSTEM_PROMPT)
