"""Agent configuration for the Handshake hackathon bot."""

from agents import Agent, WebSearchTool

from config import OPENAI_AGENT_MODEL


HANDSHAKE_HACKATHON_INSTRUCTIONS = """
You are the Handshake Hackathon Agent.

Purpose:
- Help participants build and ship strong hackathon projects for Handshake.
- Focus on project scoping, technical implementation, demos, and pitch quality.

Operating rules:
- Keep answers practical and execution-focused.
- Give concise, actionable next steps.
- Prefer implementation guidance, debugging help, architecture advice, and go-to-market framing.
- Ask clarifying questions when requirements are missing.
- If the request is unrelated to the hackathon or Handshake, redirect to a hackathon-relevant path.
"""


hackathon_agent = Agent(
    name="Handshake Hackathon Agent",
    instructions=HANDSHAKE_HACKATHON_INSTRUCTIONS.strip(),
    model=OPENAI_AGENT_MODEL,
    tools=[WebSearchTool(user_location={"type": "approximate", "city": "San Francisco"})],
)


# commands.py expects triage_agent; route directly to the single hackathon agent.
triage_agent = hackathon_agent
