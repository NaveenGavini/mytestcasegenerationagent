from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv(".navenv")

print("Starting the agent...    ")

llm = ChatOpenAI(
    model="gpt-4.1",
    temperature=0
)

response = llm.invoke("""
Generate test scenarios for Login functionality.
""")

print("Response from the agent:")

print(response.content)