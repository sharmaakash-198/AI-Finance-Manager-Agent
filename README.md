## Multi-Agent AI Finance Manager (ShortHills ADK Challenge)

This project implements a **multi-agent financial assistant** using the **Google Agent Development Kit (ADK)** and Gemini models. It ingests raw, natural‑language transaction text, parses it into structured records, enriches it with live market research via `google_search`, analyzes spending patterns with custom tools, and produces a clear, console‑friendly financial report. All outputs are educational only and **not** professional financial advice.

### Project Structure
- `agent.py` – Root `SequentialAgent` (`finance_orchestrator`) exposed as `root_agent`.
- `sub_agents/`
  - `extractor.py` – `transaction_extraction_agent` (natural‑language → structured transactions).
  - `market_research.py` – `market_research_agent` (uses `google_search`).
  - `analyzer.py` – `financial_analysis_agent` (calls custom analysis tools).
  - `advisor.py` – `advisory_agent` (final guidance + report assembly).
- `tools/finance_tools.py` – Custom tools:
  - `calculate_total_spending(transactions_json: str)`
  - `categorize_transactions(transactions_json: str)`
  - `generate_markdown_report(data_json: str)`
- `problem_statement.md` – Original assessment brief and architecture description.
- `requirements.txt` – Python dependencies.
- `.env.example` – Example environment configuration.
- `.gitignore` – Ignores `.env`, virtualenvs, and caches.

### Setup Instructions
1. **Create and activate a virtual environment (recommended)**:
   ```bash
   cd ai_finance_manager
   python -m venv .venv
   .venv\Scripts\activate  # on Windows
   ```
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Create `.env` from the example**:
   ```bash
   copy .env.example .env  # Windows
   ```
   Then edit `.env` and set:
   - `GOOGLE_API_KEY` – Gemini API key from Google AI Studio or Vertex AI.

### Running with ADK
From the `ai_finance_manager` directory:
- **CLI run**:
  ```bash
  adk run .
  ```
- **Dev UI / web run**:
  ```bash
  adk web .
  ```
The ADK CLI discovers the `root_agent` defined in `agent.py` and starts an interactive session (CLI or web) with the multi‑agent pipeline.

### How to Use
1. Start `adk run .` or `adk web .`.
2. Provide a **short paragraph** of raw transaction text, for example:
   > Salary 50000 on 1st Feb, rent 15000, groceries 6000, cab 1200, Netflix 800, SIP investment 5000.
3. The system will:
   - Extract a structured list of transactions (date, description, amount, category).
   - Fetch current savings‑rate, inflation, and best‑practice context via `google_search`.
   - Use custom tools to compute total spending and per‑category breakdowns.
   - Generate a terminal‑friendly report with clearly separated sections:
     - Input summary
     - Parsed transactions (aligned columns)
     - Financial analysis
     - Market research highlights
     - Personalized, educational guidance

### Architecture (≤150 words)
The root `finance_orchestrator` is a `SequentialAgent` that runs four sub‑agents in order: `transaction_extraction_agent`, `market_research_agent`, `financial_analysis_agent`, and `advisory_agent`. Each LLM agent uses `output_key` to write to shared session state so later agents can read previous results. The extractor focuses on structuring user input into a `transactions` list, the market research agent uses ADK’s built‑in `google_search` tool, the analysis agent calls the Python tools `calculate_total_spending` and `categorize_transactions` (passing JSON strings for robust, schema‑simple function calling), and the advisory agent combines everything into a final report via `generate_markdown_report`. Errors in tools or malformed intermediate data are handled defensively and surfaced as friendly messages instead of crashing the system.

