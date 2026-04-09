"""
Exercise 4 — Answers
====================
Fill this in after running exercise4_mcp_client.py.
"""

# ── Basic results ──────────────────────────────────────────────────────────

# Tool names as shown in "Discovered N tools" output.
TOOLS_DISCOVERED = ["search_venues", "get_venue_details"]

QUERY_1_VENUE_NAME    = "The Haymarket Vaults"
QUERY_1_VENUE_ADDRESS = "1 Dalry Road, Edinburgh"
QUERY_2_FINAL_ANSWER  = "I searched the Edinburgh venue database for venues that can hold at least 300 guests with a vegan menu, and there are currently no matches."

# ── The experiment ─────────────────────────────────────────────────────────
# Required: modify venue_server.py, rerun, revert.

EX4_EXPERIMENT_DONE = True   # True or False

# What changed, and which files did or didn't need updating? Min 30 words.
EX4_EXPERIMENT_RESULT = """
I changed only `sovereign_agent/tools/mcp_venue_server.py` and marked The Albanach
as `full`, then re-ran the client. The client code did not need any data changes.
After that, Query 1 no longer returned both Albanach and Haymarket as candidates.
It only returned The Haymarket Vaults, because the filtering now happened through
the updated MCP server state. That is the practical point of MCP here: the client
kept the same interface, but the shared tool layer changed the behaviour.
"""

# ── MCP vs hardcoded ───────────────────────────────────────────────────────

LINES_OF_TOOL_CODE_EX2 = 283   # count in exercise2_langgraph.py
LINES_OF_TOOL_CODE_EX4 = 239   # count in exercise4_mcp_client.py

# What does MCP buy you beyond "the tools are in a separate file"? Min 30 words.
MCP_VALUE_PROPOSITION = """
MCP buys more than moving helpers into another file. It gives you a stable tool
interface that multiple clients can discover and use dynamically. In this week,
the LangGraph client can call `search_venues` and `get_venue_details` without
hardcoding venue logic into itself, and in later weeks the same shared server can be 
augmented with internet-search logic. That means data and tool behaviour can 
change in one place without duplicating the update across every agent client.
"""

# ── Week 5 architecture ────────────────────────────────────────────────────
# Describe your full sovereign agent at Week 5 scale.
# At least 5 bullet points. Each bullet must be a complete sentence
# naming a component and explaining why that component does that job.

WEEK_5_ARCHITECTURE = """
- A planner component should break open-ended tasks like venue research into smaller steps because that is where autonomous reasoning is actually useful.
- An executor agent should handle the concrete tool-calling work because it can run the planner's steps cheaply and repeatedly without mixing planning and execution.
- A shared MCP tool server should sit underneath the research system so venue search, booking data, and later external integrations live behind one interface instead of being duplicated across workers.
- A filesystem memory layer should store previous searches, constraints, and outcomes so the autonomous agent does not start from zero every time Rod sends a similar request.
- An event loop or scheduler should trigger the agent from WhatsApp, API, or file events because Track A is meant to run as a headless automator rather than a turn-by-turn assistant.
- An observability and safety layer should log prompts, tool calls, failures, costs, and guardrail decisions so I can debug bad runs and keep the autonomous loop under control.
"""

# ── The guiding question ───────────────────────────────────────────────────
# Which agent for the research? Which for the call? Why does swapping feel wrong?
# Must reference specific things you observed in your runs. Min 60 words.

GUIDING_QUESTION_ANSWER = """
The research work belongs with the LangGraph side, and the call belongs with the
Rasa side. My runs made that split feel pretty obvious. In Exercise 2 the agent
was good at exploring options, pivoting after a bad venue, and handling open-ended
tool use. In Exercise 3 CALM stayed much tighter: it collected slots in order,
applied the Python rules, and refused to drift into parking questions. In
Exercise 4 the MCP client also showed the research pattern again: same agent
style, but now pulling tools from a shared server. Swapping them feels wrong
because you would either ask the research agent to make high-stakes commitments,
or ask the confirmation agent to improvise beyond its defined flow.
"""
