"""Base agent implementation with a composable tool-use loop."""

from __future__ import annotations

import abc
import logging
from dataclasses import dataclass, field
from typing import Any

from vibecode.tools.base import BaseTool, ToolResult

logger = logging.getLogger(__name__)


@dataclass
class AgentMessage:
    """A single message in the agent conversation."""

    role: str  # "user", "assistant", "system", "tool"
    content: str
    tool_call_id: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


class BaseAgent(abc.ABC):
    """Abstract base agent that processes messages and invokes tools.

    Subclass this to build concrete agents with specific system prompts,
    tool sets, and execution strategies.
    """

    def __init__(
        self,
        name: str = "agent",
        tools: list[BaseTool] | None = None,
        max_steps: int = 20,
    ) -> None:
        self.name = name
        self.tools: dict[str, BaseTool] = {}
        self.max_steps = max_steps
        self.history: list[AgentMessage] = []

        for tool in tools or []:
            self.register_tool(tool)

    def register_tool(self, tool: BaseTool) -> None:
        """Register a tool the agent can use."""
        self.tools[tool.name] = tool
        logger.info("Agent %s registered tool: %s", self.name, tool.name)

    @abc.abstractmethod
    def get_system_prompt(self) -> str:
        """Return the system prompt for this agent."""

    @abc.abstractmethod
    async def think(self, messages: list[AgentMessage]) -> AgentMessage:
        """Given conversation history, produce the next assistant message.

        This is where the LLM call happens in concrete implementations.
        """

    async def run(self, user_input: str) -> str:
        """Execute the agent loop: think -> act -> observe, up to max_steps."""
        self.history.append(AgentMessage(role="user", content=user_input))

        for step in range(self.max_steps):
            logger.debug("Agent %s step %d/%d", self.name, step + 1, self.max_steps)

            response = await self.think(self.history)
            self.history.append(response)

            # Check for tool calls in metadata
            tool_calls = response.metadata.get("tool_calls", [])
            if not tool_calls:
                return response.content

            # Execute each tool call
            for call in tool_calls:
                result = await self._execute_tool(call["name"], call.get("arguments", {}))
                self.history.append(
                    AgentMessage(
                        role="tool",
                        content=result.output,
                        tool_call_id=call.get("id"),
                        metadata={"success": result.success},
                    )
                )

        return self.history[-1].content

    async def _execute_tool(self, tool_name: str, arguments: dict[str, Any]) -> ToolResult:
        """Look up and execute a registered tool."""
        tool = self.tools.get(tool_name)
        if tool is None:
            return ToolResult(
                tool_name=tool_name,
                success=False,
                output=f"Unknown tool: {tool_name}",
            )
        try:
            return await tool.execute(**arguments)
        except Exception as exc:
            logger.exception("Tool %s failed", tool_name)
            return ToolResult(tool_name=tool_name, success=False, output=str(exc))
