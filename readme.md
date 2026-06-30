# LLM Test Scenario Generator

An AI-powered QA assistant that generates test scenarios from business requirements using OpenAI.

## Features

* Generate Functional Test Scenarios
* Generate Negative Test Scenarios
* Generate Boundary Test Scenarios
* Generate Edge Cases
* Export results to Markdown

## Project Structure

llm-test-agent/

├── app.py

├── requirements.txt

├── generated_tests/

│ └── scenarios.md

├── prompts/

│ └── test_scenario_prompt.txt

└── README.md

## Setup

Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a .env file:

```text
OPENAI_API_KEY=your_api_key_here
```

## Run

```bash
python app.py
```

Generated test scenarios will be stored in:

```text
generated_tests/scenarios.md
```

## Sample Requirement

As a user, I should be able to login using username and password.

## Future Enhancements

* Generate detailed test cases
* Generate Playwright automation scripts
* Generate API test cases
* GitHub integration
* LangChain agents
* Multi-page requirement analysis

## Author

QA Automation Engineer | Python | Playwright | AI Testing
