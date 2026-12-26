"""unity3d_agentic_workflow through a real client with a sampling handler (fleet BUG-118)."""

import pytest
from fastmcp import Client

from unity3d_mcp import server


async def _run(monkeypatch, reply):
    async def no_bridge():
        return False

    monkeypatch.setattr(server._bridge_client, "is_alive", no_bridge)
    prompts = []

    async def llm(messages, params, context):
        prompts.append(messages[0].content.text)
        return reply

    async with Client(server.app, sampling_handler=llm) as client:
        tools = {t.name: t for t in await client.list_tools()}
        result = await client.call_tool("unity3d_agentic_workflow", {"goal": "Build a test scene"})
    return tools["unity3d_agentic_workflow"].inputSchema, prompts, result.data


@pytest.mark.asyncio
async def test_agentic_workflow_returns_the_llm_plan(monkeypatch):
    schema, prompts, text = await _run(monkeypatch, "1. Check the project path")
    assert list(schema["properties"]) == ["goal"]
    assert "Build a test scene" in prompts[0]
    assert text == "Unity3D Agentic Workflow Result for 'Build a test scene':\n\n1. Check the project path"


@pytest.mark.asyncio
async def test_agentic_workflow_reports_an_empty_reply(monkeypatch):
    _, prompts, text = await _run(monkeypatch, "")
    assert prompts
    assert "failed" in text
