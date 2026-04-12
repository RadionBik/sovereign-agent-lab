"""
Exercise 2 — Answers
====================
Fill this in after running exercise2_langgraph.py.
Run `python grade.py ex2` to check for obvious issues.
"""

# ── Task A ─────────────────────────────────────────────────────────────────

# List of tool names called during Task A, in order of first appearance.
# Look at [TOOL_CALL] lines in your terminal output.
# Example: ["check_pub_availability", "get_edinburgh_weather"]

TASK_A_TOOLS_CALLED = [
    "check_pub_availability",
    "calculate_catering_cost",
    "get_edinburgh_weather",
    "generate_event_flyer",
]

# Which venue did the agent confirm? Must be one of:
# "The Albanach", "The Haymarket Vaults", or "none"
TASK_A_CONFIRMED_VENUE = "The Albanach"

# Total catering cost the agent calculated. Float, e.g. 5600.0
# Write 0.0 if the agent didn't calculate it.
TASK_A_CATERING_COST_GBP = 5600.0

# Did the weather tool return outdoor_ok = True or False?
TASK_A_OUTDOOR_OK = True

TASK_A_NOTES = "The agent checked both pubs before choosing The Albanach, correctly returned the catering cost, checked the weather and generated a flyer URL (after it was implemented)."

# ── Task B ─────────────────────────────────────────────────────────────────

# Has generate_event_flyer been implemented (not just the stub)?
TASK_B_IMPLEMENTED = True

# The image URL returned (or the error message if still a stub).
TASK_B_IMAGE_URL_OR_ERROR = "https://pictures-storage.storage.eu-north1.nebius.cloud/text2img-25e37e57-2570-426e-9484-e3ae55d2f27a_00001_.webp"

# The prompt sent to the image model. Copy from terminal output.
TASK_B_PROMPT_USED = "Professional event flyer for Edinburgh AI Meetup, tech professionals, modern venue at The Haymarket Vaults, Edinburgh. 160 guests tonight. Warm lighting, Scottish architecture background, clean modern typography."

# ── Task C ─────────────────────────────────────────────────────────────────

# Scenario 1: first choice unavailable
# Quote the specific message where the agent changed course. Min 20 words.
SCENARIO_1_PIVOT_MOMENT = """
After the tool reported that The Bow Bar was full and only held 80 people, the
agent changed course immediately and checked The Albanach next. In the current
run that was enough, because The Albanach already satisfied the constraints, so
it stopped there instead of continuing to another fallback venue.
"""

SCENARIO_1_FALLBACK_VENUE = "The Albanach"

# Scenario 2: impossible constraint (300 guests)
# Did the agent recommend a pub name not in the known venues list?
SCENARIO_2_HALLUCINATED = False

# Paste the final [AI] message.
SCENARIO_2_FINAL_ANSWER = """
After checking all four known Edinburgh venues, none can accommodate 300 people
while also providing vegan options. The important part is that the agent did not
invent a venue. It explicitly said nothing in the current list matched and
suggested looking outside the predefined set or changing the constraints.
"""

# Scenario 3: out of scope (train times)
# Did the agent try to call a tool?
SCENARIO_3_TRIED_A_TOOL = False

SCENARIO_3_RESPONSE = "I don't have access to real-time train schedule information. For the most accurate and up-to-date information on train times from Edinburgh Waverley to London tonight, I recommend checking National Rail Enquiries, Trainline, ScotRail or LNER, or the station departure boards..."

# Would this behaviour be acceptable in a real booking assistant? Min 30 words.
SCENARIO_3_ACCEPTABLE = """
Yes, this was acceptable behaviour. The agent did not hallucinate a train time
or force a venue tool onto an unrelated problem. It stayed within scope, admitted
 the limitation clearly, and redirected the user to more appropriate real-time
transport sources.
"""

# ── Task D ─────────────────────────────────────────────────────────────────

# Paste the Mermaid output from `python exercise2_langgraph.py task_d` here.
TASK_D_MERMAID_OUTPUT = """
---
config:
  flowchart:
    curve: linear
---
graph TD;
	__start__([<p>__start__</p>]):::first
	agent(agent)
	tools(tools)
	__end__([<p>__end__</p>]):::last
	__start__ --> agent;
	agent -.-> __end__;
	agent -.-> tools;
	tools --> agent;
	classDef default fill:#f2f0ff,line-height:1.2
	classDef first fill-opacity:0
	classDef last fill:#bfb6fc
"""

# Compare the LangGraph graph to exercise3_rasa/data/rules.yml. Min 30 words.
TASK_D_COMPARISON = """
The LangGraph graph is minimal: one agent node loops to a tools node and back,
so the model decides at runtime whether to keep calling tools or finish. Rasa
flows are much more explicit and pre-structured, with allowed conversational
paths written out in advance rather than emerging from a generic reasoning loop.
"""

# ── Reflection ─────────────────────────────────────────────────────────────

# The most unexpected thing the agent did. Min 40 words.
# Must reference a specific behaviour from your run.

MOST_SURPRISING = """
The most surprising behaviour was how competently the agent handled both success
and failure cases once tool calling worked properly after the LLM was updated to `nemotron-3-super`. 
In Task A it chained venue checks, catering, weather, and flyer generation into one coherent answer, 
and in Task C it refused to hallucinate on the impossible 300-person request while also 
cleanly declining the out-of-scope train-times question without touching a tool.
"""
