"""
Shared trace parsing helpers for LangGraph/LangChain agent runs.
"""

from typing import Any


def extract_tool_calls(message: Any) -> list[dict[str, Any]]:
    """Extract structured tool-call entries from a LangChain message."""
    calls: list[dict[str, Any]] = []
    native_calls = getattr(message, "tool_calls", None) or []
    for call in native_calls:
        if isinstance(call, dict) and call.get("name"):
            calls.append({
                "tool": call["name"],
                "args": call.get("args", {}),
            })
    return calls


def extract_trace_from_messages(messages: list[Any]) -> list[dict[str, Any]]:
    """Convert a LangChain message list into a simple trace structure."""
    trace: list[dict[str, Any]] = []
    for message in messages:
        role = getattr(message, "type", "unknown")
        content = message.content

        tool_calls = extract_tool_calls(message)
        if tool_calls:
            for entry in tool_calls:
                trace.append({"role": "tool_call", **entry})
            continue

        if isinstance(content, list):
            for block in content:
                if isinstance(block, dict) and block.get("type") == "tool_use":
                    trace.append({
                        "role": "tool_call",
                        "tool": block["name"],
                        "args": block.get("input", {}),
                    })
            continue

        if content:
            trace.append({"role": role, "content": str(content)})

    return trace
