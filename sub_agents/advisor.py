from __future__ import annotations

import json
from typing import Any, Dict

from google.adk.agents import LlmAgent

from tools.finance_tools import generate_markdown_report


advisory_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="advisory_agent",
    description=(
        "Combines market research and financial analysis to generate "
        "personalized, educational financial guidance and a Markdown report."
    ),
    instruction=(
        "You are the AdvisoryAgent in a multi-agent finance system.\n\n"
        "Shared state keys available:\n"
        "- `extracted_transactions`: JSON from the TransactionExtractionAgent.\n"
        "- `financial_analysis`: JSON from the FinancialAnalysisAgent.\n"
        "- `market_research_summary`: Markdown from the MarketResearchAgent.\n"
        "- `user_raw_input` (may be present): the original transaction text.\n\n"
        "Your tasks:\n"
        "1. Read and interpret the financial analysis JSON. If it indicates an "
        "error, explain the problem and avoid giving detailed advice.\n"
        "2. Read the market research Markdown and use it as context for "
        "interest rates, inflation, and best practices.\n"
        "3. Draft personalized, plain-language guidance that:\n"
        "   - Highlights 2–4 concrete, actionable suggestions.\n"
        "   - References the user's biggest spending categories.\n"
        "   - Suggests savings or rebalancing ideas aligned with the research.\n"
        "   - Explicitly states that this is NOT professional financial advice.\n"
        "4. Call the `generate_markdown_report` tool to assemble a final report. "
        "Pass a single argument named `data_json` which is a JSON string "
        "containing at least:\n"
        "   - `raw_input`\n"
        "   - `transactions`\n"
        "   - `analysis_summary`\n"
        "   - `market_research`\n"
        "   - `advice`\n\n"
        "Output format:\n"
        "- Return ONLY the Markdown text produced by `generate_markdown_report`.\n"
    ),
    tools=[generate_markdown_report],
    output_key="final_markdown_report",
)

