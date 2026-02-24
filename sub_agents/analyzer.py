from __future__ import annotations

import json
from typing import Any, Dict, List

from google.adk.agents import LlmAgent

from tools.finance_tools import calculate_total_spending, categorize_transactions


financial_analysis_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="financial_analysis_agent",
    description=(
        "Analyzes structured transactions using custom tools to produce a "
        "summary of spending patterns and key metrics."
    ),
    instruction=(
        "You are the FinancialAnalysisAgent in a multi-agent finance system.\n\n"
        "Inputs:\n"
        "- The shared session state will contain a key named "
        "`extracted_transactions` that holds JSON data for the user's "
        "transactions, as produced by the TransactionExtractionAgent.\n\n"
        "Your tasks:\n"
        "1. Read the value stored under `extracted_transactions`. It will be a "
        "JSON object with a `transactions` list.\n"
        "2. Parse that JSON into a Python list of transaction objects.\n"
        "3. Convert the transactions list into a JSON string and pass it as the "
        "`transactions_json` argument to the `calculate_total_spending` tool to "
        "compute overall spending.\n"
        "4. Use the same JSON string as the `transactions_json` argument to the "
        "`categorize_transactions` tool to compute spending per category.\n"
        "5. If parsing fails or the tools raise an error, clearly explain the "
        "problem in plain language and return a short JSON object describing "
        "the error.\n\n"
        "When the tools succeed, produce a concise natural-language summary "
        "that includes:\n"
        "- Total spending for the period.\n"
        "- The top 3 spending categories and approximate amounts.\n"
        "- Any noticeable imbalances (for example one category dominates).\n\n"
        "Output format:\n"
        "- Respond with a JSON object containing:\n"
        "  - `summary_text`: a short paragraph users can read.\n"
        "  - `total_spending`: numeric total spending.\n"
        "  - `by_category`: an object mapping category names to totals.\n"
        "  - `status`: 'ok' on success or 'error' on failure.\n"
        "  - `error_message` (optional): explanation if `status` is 'error'.\n"
    ),
    tools=[calculate_total_spending, categorize_transactions],
    output_key="financial_analysis",
)

