import os

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

# NOTE: Using GitHub models here (add your preferred token attribute)

ENDPOINT = "https://models.github.ai/inference"
MODEL_NAME = "openai/gpt-4o-mini"

MISSING_TOKEN_MESSAGE = (
    "GITHUB_TOKEN is not set.\n"
    "Create a GitHub personal access token with 'Models: read' permission, "
    "export it as GITHUB_TOKEN, then rerun.\n"
    "Check it with: pixi run GIT_TOKEN_CHECK"
)

# Step 1: Define a Prompt Template
prompt = PromptTemplate(
    input_variables=["question"],
    template="You are a helpful assistant. Answer the following question in a clear and concise way: {question}"
)


def require_github_token():
    """Return GITHUB_TOKEN, or exit with a friendly message if it is missing."""
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise SystemExit(MISSING_TOKEN_MESSAGE)
    return token


# Step 2: Connect to the model (created on first use so importing never fails)
def get_llm():
    return ChatOpenAI(
        base_url=ENDPOINT,
        api_key=require_github_token(),
        model=MODEL_NAME,
        temperature=0.7,
    )


# Step 3: Create a Function to Get AI Responses
def get_answer(question):
    # Format the prompt with the input question
    formatted_prompt = prompt.format(question=question)

    # Use the LLM to generate a response
    response = get_llm().invoke(formatted_prompt)
    return response.content


# Example Usage
if __name__ == "__main__":
    question = "What is LangChain and why is it useful?"
    answer = get_answer(question)
    print("AI Speaks:\n", answer)
