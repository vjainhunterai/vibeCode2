"""Tests for the base tool interface."""

from __future__ import annotations

import pytest

from vibecode.tools.base import BaseTool, ToolResult


@pytest.mark.asyncio
async def test_echo_tool_returns_input(echo_tool: BaseTool) -> None:
    result = await echo_tool.execute(text="ping")
    assert result.success is True
    assert result.output == "ping"


def test_tool_to_dict(echo_tool: BaseTool) -> None:
    d = echo_tool.to_dict()
    assert d["name"] == "echo"
    assert "description" in d
    assert "parameters" in d


def test_tool_result_fields() -> None:
    result = ToolResult(tool_name="test", success=True, output="ok")
    assert result.tool_name == "test"
    assert result.metadata == {}
