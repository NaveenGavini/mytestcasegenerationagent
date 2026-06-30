from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv(".navenv")

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

with open("prompts/test_scenario_prompt.txt", "r") as f:
    prompt_template = f.read()

requirement = """
As a user, I should be able to login using username and password.
"""

prompt = prompt_template.replace("{requirement}", requirement)

response = client.responses.create(
    model="gpt-5",
    input=prompt
)

scenarios = response.output_text

os.makedirs("generated_tests", exist_ok=True)

with open("generated_tests/scenarios.md", "w") as f:
    f.write(scenarios)

print("Test scenarios generated successfully!")
print(scenarios)