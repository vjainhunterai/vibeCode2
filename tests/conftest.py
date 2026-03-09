"""Shared test fixtures."""

from __future__ import annotations

from typing import Any

import pytest

from vibecode.agents.base import AgentMessage, BaseAgent
from vibecode.tools.base import BaseTool, ToolResult


class EchoTool(BaseTool):
    """A simple tool for testing that echoes its input."""

    @property
    def name(self) -> str:
        return "echo"

    @property
    def description(self) -> str:
        return "Echoes the input back."

    @property
    def parameters_schema(self) -> dict[str, Any]:
        return {"type": "object", "properties": {"text": {"type": "string"}}}

    async def execute(self, **kwargs: Any) -> ToolResult:
        text = kwargs.get("text", "")
        return ToolResult(tool_name=self.name, success=True, output=text)


class StubAgent(BaseAgent):
    """A deterministic agent for testing — returns canned responses."""

    def __init__(self, responses: list[str], **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._responses = list(responses)
        self._call_index = 0

    def get_system_prompt(self) -> str:
        return "You are a test agent."

    async def think(self, messages: list[AgentMessage]) -> AgentMessage:
        content = self._responses[self._call_index % len(self._responses)]
        self._call_index += 1
        return AgentMessage(role="assistant", content=content)


@pytest.fixture
def echo_tool() -> EchoTool:
    return EchoTool()


@pytest.fixture
def stub_agent() -> StubAgent:
    return StubAgent(responses=["Hello from stub agent."], name="stub")
