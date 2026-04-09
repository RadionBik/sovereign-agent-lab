"""
Shared trace parsing helpers for LangGraph/LangChain agent runs.
"""

import json
from typing import Any

STEP_LIMIT_FALLBACK = (
    "I hit the step limit before I could finish cleanly. "
    "Please try again, relax the constraints, or allow more steps."
)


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


def extract_final_answer(trace: list[dict[str, Any]]) -> str:
    """Return the last AI message content from a parsed trace."""
    final_answer = ""
    for entry in trace:
        if entry["role"] == "ai" and entry.get("content"):
            final_answer = entry["content"]
    return final_answer


def extract_tool_call_summary(trace: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return a stable summary view containing only tool name and args."""
    return [
        {
            "tool": entry["tool"],
            "args": entry.get("args", {}),
        }
        for entry in trace
        if entry["role"] == "tool_call"
    ]


def apply_trace_fallback(trace: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """
    Replace generic step-limit style answers with a deterministic fallback.

    This keeps the agent from returning low-signal messages like
    "Sorry, need more steps to process this request." after the trace already
    contains enough evidence to summarize the outcome.
    """
    final_answer = extract_final_answer(trace)
    if not _needs_fallback(final_answer):
        return trace

    fallback = _build_fallback_from_last_tool(trace)
    if not fallback:
        fallback = STEP_LIMIT_FALLBACK

    updated = list(trace)
    for i in range(len(updated) - 1, -1, -1):
        if updated[i]["role"] == "ai":
            updated[i] = {"role": "ai", "content": fallback}
            return updated

    updated.append({"role": "ai", "content": fallback})
    return updated


def _needs_fallback(final_answer: str) -> bool:
    if not final_answer or not final_answer.strip():
        return True

    lowered = final_answer.lower()
    generic_markers = [
        "sorry, need more steps",
        "need more steps to process this request",
    ]
    return any(marker in lowered for marker in generic_markers)


def _build_fallback_from_last_tool(trace: list[dict[str, Any]]) -> str:
    for i in range(len(trace) - 1, -1, -1):
        entry = trace[i]
        if entry["role"] != "tool":
            continue
        parsed = _parse_tool_payload(entry.get("content", ""))
        if not parsed:
            continue

        if "matches" in parsed and "count" in parsed:
            if parsed.get("count", 0) == 0:
                return "I searched the venue database and found no venues matching the current constraints."

            matches = parsed.get("matches", [])
            names = [m.get("name") for m in matches if m.get("name")]
            if names:
                joined = ", ".join(names[:3])
                return f"I found matching venues in the database: {joined}."

        if parsed.get("success") and parsed.get("address"):
            name = parsed.get("name") or parsed.get("pub_name") or "the venue"
            return f"I found the venue details for {name}: {parsed['address']}."

        if parsed.get("success") and "meets_all_constraints" in parsed:
            pub_name = parsed.get("pub_name", "the venue")
            if parsed.get("meets_all_constraints") is True:
                return f"{pub_name} meets all of the requested constraints."
            return f"{pub_name} does not meet all of the requested constraints."

    return ""


def _parse_tool_payload(content: str) -> dict[str, Any] | None:
    try:
        parsed = json.loads(content)
    except Exception:
        return None
    return parsed if isinstance(parsed, dict) else None
