from __future__ import annotations

from pydantic import BaseModel, Field
from typing import List

from google.adk.agents import LlmAgent


class Transaction(BaseModel):
    """Single financial transaction extracted from user text."""

    date: str = Field(
        ...,
        description=(
            "The transaction date as a human-readable string (for example '2025-01-15' "
            "or '15 Jan 2025')."
        ),
    )
    description: str = Field(
        ...,
        description="Short description such as 'groceries', 'rent', or 'salary'.",
    )
    amount: float = Field(
        ...,
        description="Signed numeric amount. Expenses should be negative, income positive.",
    )
    category: str = Field(
        ...,
        description=(
            "High-level category such as 'housing', 'food', 'transport', "
            "'entertainment', 'savings', 'income', etc."
        ),
    )


class ExtractionOutput(BaseModel):
    """Structured output for the TransactionExtractionAgent."""

    transactions: List[Transaction] = Field(
        ...,
        description=(
            "List of structured transactions parsed from the user input. "
            "Return an empty list ONLY if validation fails and you already "
            "explained the issue to the user."
        ),
    )


transaction_extraction_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="transaction_extraction_agent",
    description="Extracts structured transactions from raw user text.",
    instruction=(
        "You are the TransactionExtractionAgent in a multi-agent finance system.\n\n"
        "Responsibilities:\n"
        "1. Read the raw user input that describes their financial transactions and "
        "attempt to extract a clean list of transactions.\n"
        "   - Normalize each entry into: date, description, amount, category.\n"
        "   - Use negative amounts for expenses (money going out) and positive "
        "amounts for income (money coming in).\n"
        "   - Choose simple, human-understandable categories such as 'housing', "
        "'food', 'transport', 'utilities', 'subscriptions', 'entertainment', "
        "'savings', 'debt', or 'income'.\n"
        "   - If the input is too vague or unusable, you may return an empty list "
        "and briefly explain the issue in natural language.\n\n"
        "Output format:\n"
        "- You MUST respond using ONLY the JSON structure defined by the "
        "`ExtractionOutput` schema (no extra commentary).\n"
    ),
    output_schema=ExtractionOutput,
    output_key="extracted_transactions",
)

