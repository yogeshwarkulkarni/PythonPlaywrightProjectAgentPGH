from agent_framework import Agent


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
