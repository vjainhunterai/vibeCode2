# VibeCode

A Python agent development framework with composable tools, structured configuration, and lifecycle management.

## Project Structure

```
src/vibecode/
├── agents/          # Base agent + runner (tool-use loop, lifecycle hooks)
│   ├── base.py      # BaseAgent ABC with think-act-observe loop
│   └── runner.py    # AgentRunner for orchestration
├── tools/           # Composable tool interface
│   └── base.py      # BaseTool ABC + ToolResult
├── config/          # Settings via pydantic-settings (.env support)
│   └── settings.py
├── utils/           # Logging, helpers
│   └── logging.py
└── cli.py           # CLI entry point
```

## Quick Start

```bash
# Install in development mode
make dev

# Run tests
make test

# Lint & format
make lint
make format

# Type check
make typecheck
```

## Configuration

Copy `.env.example` to `.env` and set your values. All settings use the `VIBECODE_` prefix.

## Building an Agent

```python
from vibecode.agents.base import BaseAgent, AgentMessage
from vibecode.tools.base import BaseTool, ToolResult

class MyTool(BaseTool):
    @property
    def name(self) -> str:
        return "my_tool"

    @property
    def description(self) -> str:
        return "Does something useful."

    async def execute(self, **kwargs) -> ToolResult:
        return ToolResult(tool_name=self.name, success=True, output="done")

class MyAgent(BaseAgent):
    def get_system_prompt(self) -> str:
        return "You are a helpful agent."

    async def think(self, messages: list[AgentMessage]) -> AgentMessage:
        # Integrate your LLM call here
        ...
```

## Development

This project uses:
- **hatchling** for packaging (src layout)
- **ruff** for linting and formatting
- **mypy** for static type checking
- **pytest** + pytest-asyncio for testing
- **pydantic-settings** for configuration
- **structlog** for structured logging
- **pre-commit** for git hooks
