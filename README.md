# JPMC Finance Advisor – Multi-Agent System

A production-style multi-agent system where a **Client**, **Advisor**, and **Analyst** collaborate to produce a personalized investment recommendation. Built for the JPMC ML first-round interview.

## Architecture

- **Client Agent**: Simulated client that produces a financial profile (age, risk aversion, assets, investments, goals).
- **Advisor Agent**: The only agent that interacts with both the client and the analyst. Defines research tasks for the analyst and synthesizes the final recommendation.
- **Analyst Agent**: Has access to the internet (optional), a financial knowledge base, market data (Yahoo Finance), and market news. Produces research for the advisor.

Flow: **Client profile** → **Advisor planning** → **Analyst research** → **Advisor provides final advice** (with optional structured validation).

## Requirements

- Python 3.10+
- OpenAI API key (required)
- Serper API key (optional; for web search in the Analyst)

## Setup

1. **Clone and create a virtual environment**

   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   # source .venv/bin/activate  # macOS/Linux
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**

   Copy `.env.example` to `.env` and set:

   ```bash
   cp .env.example .env
   # Edit .env:
   # OPENAI_API_KEY=sk-your-key-here
   # SERPER_API_KEY=...   # optional, for web search
   ```

## Run

From the project root:

```bash
python main.py
```

Options:

- `python main.py --output result.txt` – write the final result to a file.
- `python main.py --verbose` – verbose logging and print validated recommendation JSON when parseable.

## Project layout

```
├── config/
│   ├── agents.yaml      # Agent roles, goals, backstories
│   ├── tasks.yaml       # Task definitions and flow
│   └── settings.py      # Env loading and validation
├── model/
│   └── investment_models.py   # Pydantic models and output parsing
├── tools/
│   ├── internet_tools.py     # Web search (Serper, optional)
│   ├── knowledge_tools.py    # Financial knowledge store
│   ├── yahoo_finance_tool.py  # Market data
│   ├── market_news_tool.py   # News headlines
│   └── risk_assessment_tool.py
├── main.py              # Entry point, CLI, output validation
├── crew.py              # CrewAI crew and agents
├── requirements.txt
├── .env.example
└── README.md
```

## Output

The run prints the raw crew output and, when the advisor’s reply contains a valid JSON block, a **validated** recommendation (via `InvestmentRecommendation`) with:

- `client_age`, `risk_level`, `portfolio_allocation`, `reasoning`

Use `--verbose` to also print the full JSON.

## License

Internal use / interview submission.
