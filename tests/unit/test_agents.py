"""Tests for the base agent and agent runner."""

from __future__ import annotations

import pytest

from tests.conftest import EchoTool, StubAgent
from vibecode.agents.runner import AgentRunner


@pytest.mark.asyncio
async def test_stub_agent_returns_response() -> None:
    agent = StubAgent(responses=["world"], name="test")
    result = await agent.run("hello")
    assert result == "world"


@pytest.mark.asyncio
async def test_agent_registers_tools() -> None:
    tool = EchoTool()
    agent = StubAgent(responses=["done"], name="test", tools=[tool])
    assert "echo" in agent.tools


@pytest.mark.asyncio
async def test_agent_runner_runs_agent() -> None:
    runner = AgentRunner()
    agent = StubAgent(responses=["result"], name="test-agent")
    runner.register(agent)
    result = await runner.run("test-agent", "input")
    assert result == "result"


@pytest.mark.asyncio
async def test_agent_runner_unknown_agent_raises() -> None:
    runner = AgentRunner()
    with pytest.raises(KeyError, match="no-such-agent"):
        await runner.run("no-such-agent", "input")


@pytest.mark.asyncio
async def test_agent_history_tracks_messages() -> None:
    agent = StubAgent(responses=["reply"], name="test")
    await agent.run("question")
    assert len(agent.history) == 2
    assert agent.history[0].role == "user"
    assert agent.history[1].role == "assistant"
