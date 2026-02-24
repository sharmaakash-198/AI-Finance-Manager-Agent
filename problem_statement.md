## ShortHills ADK Challenge – Multi-Agent AI Finance Manager

### 1. Problem Statement
Many individuals struggle to understand where their money goes each month and how external market conditions (interest rates, inflation, etc.) affect them. Existing tools are often either too simple (manual spreadsheets) or too complex (professional dashboards). The goal of this project is to build a **Multi-Agent AI Finance Manager** on top of **Google ADK** that can ingest raw user transaction text, analyze spending behavior, incorporate live market research, and then generate a concise, readable financial advisory report.

### 2. Objectives
- **Extract** structured transactions from messy, free-form user descriptions.
- **Research** current savings account rates, inflation trends, and general personal finance guidance using the built-in **`google_search`** tool.
- **Analyze** cash flow and spending patterns using custom Python tools.
- **Advise** the user with personalized, plain-language suggestions and a Markdown report.

### 3. Architecture Overview
- **Root Orchestrator**: `finance_orchestrator` (a `SequentialAgent`) runs the full pipeline in order.
- **Sub-Agents**:
  - `transaction_extraction_agent` – validates input and produces structured JSON transactions.
  - `market_research_agent` – uses `google_search` to gather financial context and trends.
  - `financial_analysis_agent` – calls custom tools to compute totals and category breakdowns.
  - `advisory_agent` – merges analysis and research into user-facing guidance and a Markdown report.
- Agents communicate via **shared session state** (using `output_key`) and follow a strict **sequential orchestration pattern**.

### 4. Tools
- **Built-in**: `google_search` (ADK Google Search tool).
- **Custom tools** in `tools/finance_tools.py`:
  - `calculate_total_spending(transactions: list) -> float`
  - `categorize_transactions(transactions: list) -> dict`
  - `generate_markdown_report(data: dict) -> str`

### 5. Constraints & Validation
- Uses a **stable Gemini model** (e.g., `gemini-2.5-flash`) for all LLM agents.
- Performs basic **input validation**:
  - Rejects empty input.
  - Rejects inputs over 1000 characters.
  - Requires at least one numeric amount to proceed.
- Handles:
  - Missing or invalid API key configuration.
  - Invalid or malformed JSON from intermediate agents.
  - Tool execution failures without crashing the root orchestrator.

