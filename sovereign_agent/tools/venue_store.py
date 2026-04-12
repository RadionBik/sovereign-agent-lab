"""
Shared Edinburgh venue data and lookup helpers.

This module is the single source of truth for the Week 1 venue dataset.
Both the direct LangChain tools and the MCP server read from here so venue
data stays consistent across clients.
"""

from typing import Any

VENUES: dict[str, dict[str, Any]] = {
    "The Albanach": {
        "capacity": 180,
        "vegan": True,
        "status": "available",
        "address": "2 Hunter Square, Edinburgh",
    },
    "The Haymarket Vaults": {
        "capacity": 160,
        "vegan": True,
        "status": "available",
        "address": "1 Dalry Road, Edinburgh",
    },
    "The Guilford Arms": {
        "capacity": 200,
        "vegan": False,
        "status": "available",
        "address": "1 West Register Street, Edinburgh",
    },
    "The Bow Bar": {
        "capacity": 80,
        "vegan": True,
        "status": "full",
        "address": "80 West Bow, Edinburgh",
    },
}


def get_venue(pub_name: str) -> dict[str, Any] | None:
    """Return a single venue record by exact name."""
    return VENUES.get(pub_name)


def search_venues(min_capacity: int, requires_vegan: bool) -> list[dict[str, Any]]:
    """Return available venues that satisfy the requested constraints."""
    return [
        {"name": name, **info}
        for name, info in VENUES.items()
        if info["capacity"] >= min_capacity
        and (not requires_vegan or info["vegan"])
        and info["status"] == "available"
    ]
