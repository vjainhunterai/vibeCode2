"""Base tool interface for agent tool-use."""

from __future__ import annotations

import abc
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolResult:
    """The result returned after a tool execution."""

    tool_name: str
    success: bool
    output: str
    metadata: dict[str, Any] = field(default_factory=dict)


class BaseTool(abc.ABC):
    """Abstract base class for tools that agents can invoke.

    Each tool must declare a name, description, and parameter schema so
    that the LLM can decide when and how to call it.
    """

    @property
    @abc.abstractmethod
    def name(self) -> str:
        """Unique identifier for this tool."""

    @property
    @abc.abstractmethod
    def description(self) -> str:
        """Human-readable description shown to the LLM."""

    @property
    def parameters_schema(self) -> dict[str, Any]:
        """JSON Schema describing the tool's accepted parameters.

        Override in subclasses to advertise parameters to the model.
        """
        return {}

    @abc.abstractmethod
    async def execute(self, **kwargs: Any) -> ToolResult:
        """Run the tool with the given arguments and return a result."""

    def to_dict(self) -> dict[str, Any]:
        """Serialize the tool definition for an LLM tool-use API."""
        return {
            "name": self.name,
            "description": self.description,
            "parameters": self.parameters_schema,
        }
