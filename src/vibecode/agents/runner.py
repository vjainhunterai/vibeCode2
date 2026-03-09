"""Agent runner - orchestrates agent execution with lifecycle hooks."""

from __future__ import annotations

import asyncio
import logging
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from vibecode.agents.base import BaseAgent

logger = logging.getLogger(__name__)


class AgentRunner:
    """Manages agent lifecycle: setup, execution, and teardown.

    Provides hooks for observability, error handling, and graceful shutdown.
    """

    def __init__(self) -> None:
        self._agents: dict[str, BaseAgent] = {}
        self._hooks: dict[str, list[Any]] = {
            "before_run": [],
            "after_run": [],
            "on_error": [],
        }

    def register(self, agent: BaseAgent) -> None:
        """Register an agent with the runner."""
        self._agents[agent.name] = agent
        logger.info("Registered agent: %s", agent.name)

    def add_hook(self, event: str, callback: Any) -> None:
        """Add a lifecycle hook callback."""
        if event not in self._hooks:
            raise ValueError(f"Unknown hook event: {event}")
        self._hooks[event].append(callback)

    async def run(self, agent_name: str, user_input: str) -> str:
        """Run a registered agent with the given input."""
        agent = self._agents.get(agent_name)
        if agent is None:
            raise KeyError(f"No agent registered with name: {agent_name}")

        for hook in self._hooks["before_run"]:
            await hook(agent_name, user_input)

        try:
            result = await agent.run(user_input)
        except Exception as exc:
            for hook in self._hooks["on_error"]:
                await hook(agent_name, exc)
            raise
        else:
            for hook in self._hooks["after_run"]:
                await hook(agent_name, result)
            return result

    async def run_parallel(self, tasks: list[tuple[str, str]]) -> list[str]:
        """Run multiple agent tasks concurrently.

        Args:
            tasks: List of (agent_name, user_input) tuples.

        Returns:
            List of results in the same order as the input tasks.
        """
        coros = [self.run(name, inp) for name, inp in tasks]
        return list(await asyncio.gather(*coros))
