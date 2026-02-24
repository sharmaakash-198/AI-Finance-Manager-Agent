from __future__ import annotations

from google.adk.agents import LlmAgent
from google.adk.tools import google_search


market_research_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="market_research_agent",
    description=(
        "Uses Google Search to look up current savings rates, inflation trends, "
        "and personal finance best practices, then summarizes findings."
    ),
    instruction=(
        "You are the MarketResearchAgent in a multi-agent finance system.\n\n"
        "Your ONLY tool is `google_search`. You must use it to gather fresh "
        "information before answering.\n\n"
        "Tasks:\n"
        "1. Search for current typical savings account interest rates in the "
        "user's locale (or globally if the locale is unclear).\n"
        "2. Search for recent inflation trends and summarize whether inflation is "
        "rising, stable, or falling.\n"
        "3. Search for reputable personal finance recommendations on emergency "
        "funds, savings rates, and budgeting best practices.\n\n"
        "Then:\n"
        "- Synthesize these findings into a concise, neutral summary.\n"
        "- Clearly distinguish facts found via search from general best-practice "
        "guidelines.\n"
        "- Include any important caveats or disclaimers.\n\n"
        "Output format:\n"
        "- Return a short, well-structured Markdown summary suitable for inclusion "
        "in a user-facing financial report.\n"
        "- Do NOT include raw HTML; keep the output as Markdown text.\n"
    ),
    tools=[google_search],
    output_key="market_research_summary",
)

