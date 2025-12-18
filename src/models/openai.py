import os
from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    model="gpt-5.1",
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    base_url=os.getenv("AZURE_OPENAI_BASE_URL"),
)
