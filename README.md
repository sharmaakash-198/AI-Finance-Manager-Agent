## Multi-Agent AI Finance Manager (ShortHills ADK Challenge)

This project implements a **multi-agent financial assistant** using the **Google Agent Development Kit (ADK)**. It ingests raw transaction text, validates and parses it into structured records, runs market research with `google_search`, analyzes spending patterns with custom tools, and produces a Markdown financial advisory report.

### Project Structure
- `agent.py` – Root `SequentialAgent` (`finance_orchestrator`) used as `root_agent`.
- `sub_agents/`
  - `extractor.py` – `transaction_extraction_agent` (validation + JSON transaction extraction).
  - `market_research.py` – `market_research_agent` (uses `google_search`).
  - `analyzer.py` – `financial_analysis_agent` (uses custom analysis tools).
  - `advisor.py` – `advisory_agent` (final advice + Markdown report).
- `tools/finance_tools.py` – Custom tools:
  - `calculate_total_spending`
  - `categorize_transactions`
  - `generate_markdown_report`
- `problem_statement.md` – Challenge-aligned problem and architecture description.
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
  adk run
  ```
- **Dev UI / web run**:
  ```bash
  adk web
  ```
The ADK CLI discovers the `root_agent` defined in `agent.py` and exposes an interactive chat UI.

### How to Use
1. Start `adk run` or `adk web`.
2. Provide a **short paragraph** of raw transaction text, for example:
   > Salary 50000 on 1st Feb, rent 15000, groceries 6000, cab 1200, Netflix 800, SIP investment 5000.
3. The system will:
   - Validate your input (non-empty, < 1000 chars, at least one numeric value).
   - Extract structured transactions.
   - Fetch market context with `google_search`.
   - Analyze spending with custom tools.
   - Generate a Markdown report with educational, non-professional guidance.

### Architecture (≤150 words)
The root `finance_orchestrator` is a `SequentialAgent` that runs four sub-agents in order: `transaction_extraction_agent`, `market_research_agent`, `financial_analysis_agent`, and `advisory_agent`. Each LLM agent uses `output_key` to write to shared session state so later agents can read previous results. The extractor validates and structures user input, the market research agent uses ADK’s built-in `google_search` tool, the analysis agent calls custom Python tools for numeric calculations and categorization, and the advisory agent combines everything into a final Markdown report via `generate_markdown_report`. Errors in tools or malformed intermediate data are surfaced as friendly messages instead of crashing the system.

