"""Internet search tool for the Analyst agent (optional: requires SERPER_API_KEY)."""
from __future__ import annotations

import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

try:
    from crewai_tools import SerperDevTool
except ImportError:
    SerperDevTool = None

from crewai.tools import BaseTool

if load_dotenv is not None:
    _root = Path(__file__).resolve().parent.parent
    _env_path = _root / ".env"
    if _env_path.exists():
        load_dotenv(_env_path)

if SerperDevTool is not None and os.environ.get("SERPER_API_KEY", "").strip():
    internet_tool = SerperDevTool()
else:

    class _NoSearchTool(BaseTool):
        name: str = "Web Search (unconfigured)" if SerperDevTool is not None else "Web Search (unavailable)"
        description: str = (
            "Web search is not configured. Set SERPER_API_KEY in .env to enable. "
            "Use other analyst tools (Yahoo Finance, Market News, Knowledge Base) for research."
            if SerperDevTool is not None
            else "Web search not installed. Use Yahoo Finance, Market News, and Financial Knowledge Base for research."
        )

        def _run(self, query: str = "") -> str:
            if SerperDevTool is not None:
                return "Web search unavailable: SERPER_API_KEY not set. Rely on Yahoo Finance, Market News, and Financial Knowledge Base tools for this research."
            return "Web search unavailable. Use other analyst tools for market and knowledge lookup."

    internet_tool = _NoSearchTool()
