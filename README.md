# AI Research Agent

An autonomous AI research agent built with LangChain and Groq that researches any topic using real-time web search and produces structured professional reports.

## How It Works
```
User gives topic
      ↓
Agent THINKS — what tools do I need?
      ↓
Agent ACTS — searches web, reads articles
      ↓
Agent OBSERVES — processes results
      ↓
Agent REPEATS — until enough data collected
      ↓
Agent WRITES — structured research report
```

## Features

- **ReAct Loop** — Think → Act → Observe cycle runs autonomously
- **Web Search** — Tavily search finds latest real-time information
- **Web Scraper** — Reads full article content for deeper analysis
- **Report Writer** — LLM compiles findings into structured report
- **Source Citations** — Every report includes verified sources
- **Infinite Loop Protection** — max_iterations prevents runaway agents

## Tech Stack

- **LangChain** — Agent orchestration and ReAct framework
- **Groq** — LLM inference (Llama 3.3 70B)
- **Tavily** — Real-time web search API built for AI agents
- **LangChain Hub** — ReAct prompt template

## Project Structure
```
├── agent.py       ← Main agent logic + ReAct executor
├── tools.py       ← 3 tools: search, scraper, report writer
├── prompts.py     ← Agent system prompt and instructions
├── .env           ← API keys (not committed)
└── requirements.txt
```

## Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Add API keys to .env
GROQ_API_KEY=your_key
TAVILY_API_KEY=your_key

# Run agent
python agent.py
```

## Example Output

**Input:** `Bitcoin price predictions 2026`

**Output:**
```
# Bitcoin Price Prediction Report 2026

## Summary
Bitcoin price predictions for 2026 vary widely ranging 
from $75,000 to $225,000...

## Key Findings
- Institutional adoption driving price growth
- Regulatory environment major factor
- Technical analysis suggests $110,000 target

## Detailed Analysis
...

## Sources
CNBC, CoinCodex, Binance, Yahoo Finance

## Date: 2026-03-15
```

## Architecture
```
agent.py
├── LLM (Groq Llama 3.3 70B)
├── Tools
│   ├── TavilySearch     → real-time web search
│   ├── WebScraper       → full article content
│   └── ReportWriter     → structured output
└── AgentExecutor
    ├── verbose=True      → shows thinking process
    └── max_iterations=10 → prevents infinite loops
```