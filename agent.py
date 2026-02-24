from __future__ import annotations

from typing import Any, Dict

from google.adk.agents import LlmAgent, SequentialAgent

from sub_agents.extractor import transaction_extraction_agent
from sub_agents.market_research import market_research_agent
from sub_agents.analyzer import financial_analysis_agent
from sub_agents.advisor import advisory_agent


def _build_global_instruction() -> str:
    """Global safety and behavior guidelines for the finance manager system."""
    return (
        "You are part of a prototype AI Finance Manager system.\n"
        "- You must treat all outputs as educational information only, not "
        "professional financial advice.\n"
        "- Never claim to be a certified financial planner or advisor.\n"
        "- If information is uncertain or depends on personal circumstances, "
        "clearly state the assumptions and limitations.\n"
    )


finance_orchestrator = SequentialAgent(
    name="finance_orchestrator",
    description=(
        "Root orchestrator that runs the multi-agent financial analysis "
        "pipeline in a strict sequence."
    ),
    # The SequentialAgent itself does not call tools; it simply runs sub-agents.
    sub_agents=[
        transaction_extraction_agent,
        market_research_agent,
        financial_analysis_agent,
        advisory_agent,
    ],
)


root_agent: LlmAgent | SequentialAgent = finance_orchestrator
"""
Entry point for ADK CLI (`adk run`, `adk web`).

The root agent is a SequentialAgent that orchestrates four sub-agents:
1. TransactionExtractionAgent
2. MarketResearchAgent
3. FinancialAnalysisAgent
4. AdvisoryAgent
"""

