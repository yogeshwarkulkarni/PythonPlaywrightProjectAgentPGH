import os
import sys

from agent_framework import Agent
from agent_framework.anthropic import AnthropicClient
from agent_framework.openai import OpenAIChatClient
from dotenv import load_dotenv


def build_client():
    """Create a chat client from .env; the provider is picked from the API key."""
    load_dotenv()
    key = os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY", "")
    model = os.getenv("OPENAI_MODEL") or os.getenv("ANTHROPIC_MODEL")
    if not key or key.startswith("<") or not model:
        sys.exit("Set a real API key and model in .env (OPENAI_API_KEY / OPENAI_MODEL).")

    # Anthropic keys start with "sk-ant-"; anything else is treated as OpenAI.
    if key.startswith("sk-ant-"):
        return AnthropicClient(model=model, api_key=key)
    return OpenAIChatClient(model=model, api_key=key)


def create_agent(client, name, description, instruction, tools=None):
    if tools is None:
        tools = []
    return Agent(
        client=client,
        name=name,
        description=description,
        instructions=instruction,
        tools=tools
    )
