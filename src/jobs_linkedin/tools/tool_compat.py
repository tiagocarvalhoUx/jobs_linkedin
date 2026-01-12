"""Compatibility shim for `crewai_tools.BaseTool`.

If the installed `crewai_tools` package does not provide `BaseTool`, this module
will try to alias a compatible class (`RagTool`) or provide a minimal shim that
raises NotImplementedError when `_run` is called. This keeps the project runnable
while giving a clear warning to upgrade/downgrade `crewai_tools`.
"""
from __future__ import annotations

import warnings

try:
    from crewai_tools import BaseTool  # type: ignore
except Exception:
    try:
        from crewai_tools import RagTool as BaseTool  # type: ignore
        warnings.warn("crewai_tools.BaseTool not found; using RagTool as BaseTool for compatibility.", RuntimeWarning)
    except Exception:
        warnings.warn("crewai_tools.BaseTool and RagTool not found; using a lightweight BaseTool shim. Consider installing a compatible crewai_tools version.", RuntimeWarning)

        class BaseTool:
            """Minimal compatibility shim for BaseTool used by this project."""
            name: str = "compatible-tool"
            description: str = "Compatibility shim for BaseTool (no-op)"

            def __init__(self, *args, **kwargs):
                pass

            def _run(self, *args, **kwargs):
                raise NotImplementedError("BaseTool shim: _run must be implemented by the concrete tool")
