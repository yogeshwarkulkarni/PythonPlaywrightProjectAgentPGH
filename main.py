import asyncio
import os
import sys
from pathlib import Path

from agent_framework import AgentResponseUpdate
from agent_framework.anthropic import AnthropicClient
from agent_framework.openai import OpenAIChatClient
from dotenv import load_dotenv


from agents.create_test_plan_agent import build_create_detailed_test_plan_agent
from workflow.sequential_workflow import build_sequential_workflow

load_dotenv()

_key = os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY", "")
_model = os.getenv("OPENAI_MODEL") or os.getenv("ANTHROPIC_MODEL")
if not _key or _key.startswith("<") or not _model:
    sys.exit("Set a real API key and model in .env (OPENAI_API_KEY / OPENAI_MODEL).")

# Pick the provider from the key: Anthropic keys start with "sk-ant-", anything else is OpenAI.
if _key.startswith("sk-ant-"):
    client = AnthropicClient(model=_model, api_key=_key)
else:
    client = OpenAIChatClient(model=_model, api_key=_key)

create_test_plan_agent = build_create_detailed_test_plan_agent(client)

# Build workflow
workflow = build_sequential_workflow(create_test_plan_agent).build()


def _text(data):
    """Best-effort extraction of readable text from workflow event payloads."""
    for attr in ("agent_response", "full_conversation"):
        inner = getattr(data, attr, None)
        if inner is not None:
            data = inner
            break
    if isinstance(data, list):
        return "\n".join(_text(m) for m in data)
    return getattr(data, "text", None) or str(data)


async def main():
    initial_prompt = (
        "Using the site URL 'http://localhost:3000' fetch this URL to use to create test plan"
    )

    last_output = None
    chunks = []  # streamed text pieces of the agent's response
    async for event in workflow.run(initial_prompt, stream=True):
        if event.type == "output":
            if isinstance(event.data, AgentResponseUpdate):
                if event.data.text:
                    chunks.append(event.data.text)
                    print(event.data.text, end="", flush=True)
            else:
                last_output = _text(event.data)
                print(last_output)
        elif event.type == "failed":
            d = event.details
            print(f"Workflow failed: {d.error_type}: {d.message}" if d else "Workflow failed",
                  file=sys.stderr, flush=True)
            # The stream doesn't close after a failure (and MCP cleanup can hang), so exit hard.
            os._exit(1)

    if chunks:
        last_output = "".join(chunks)
        print("\n" + "-" * 80)

    if last_output:
        out_path = Path(__file__).resolve().parent / "test_plan.md"
        out_path.write_text(last_output, encoding="utf-8")
        print(f"Saved {out_path}")
    else:
        print("No output produced; test_plan.md was not written.", file=sys.stderr)


if __name__ == '__main__':
    asyncio.run(main())
    # The Playwright MCP subprocess can keep the interpreter alive after the work is done,
    # so exit explicitly once the plan has been saved.
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(0)
