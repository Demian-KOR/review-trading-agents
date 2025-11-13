# AI Trading System

> **Advanced Multi-Agent Investment Decision Platform powered by LangGraph**

An institutional-grade AI trading system that leverages specialized agents for comprehensive market analysis, adversarial research debates, and intelligent portfolio management.

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![LangGraph](https://img.shields.io/badge/LangGraph-1.0+-green.svg)](https://github.com/langchain-ai/langgraph)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Overview

AI Trading System combines cutting-edge AI agent technology with professional-grade financial data sources to deliver:

- **Multi-Agent Analysis**: Specialized agents for fundamental, technical, sentiment, and news analysis
- **Adversarial Research**: Bull/Bear debate system for balanced perspectives
- **Deep Research**: ReACT-based agents for complex market investigations
- **Premium Data Integration**: Refinitiv, Bloomberg, and open-source data sources
- **Comprehensive Sentiment**: News and social media sentiment analysis
- **Risk Management**: Portfolio risk assessment and position sizing
- **MCP Extensible**: Designed for extension via Model Context Protocol

---

## Architecture

### Agent Structure

```
┌─────────────────────────────────────────────────────────┐
│              LangGraph Orchestration                    │
└────────────────┬────────────────────────────────────────┘
                 │
    ┌────────────┴────────────┬──────────────┬─────────────┐
    ▼                         ▼              ▼             ▼
┌─────────┐            ┌─────────┐     ┌─────────┐  ┌─────────┐
│Analyst  │            │Research │     │Trading  │  │Portfolio│
│Agents   │            │Team     │     │Agent    │  │Manager  │
│         │            │         │     │         │  │         │
│•Fundmtl │            │•Bull    │     │•Execute │  │•Risk    │
│•Tech    │──Analysis─▶│•Bear    │──▶  │•Timing  │─▶│•Alloc   │
│•Sentmnt │            │•Debate  │     │         │  │         │
│•News    │            │•Deep    │     │         │  │         │
│         │            │ Research│     │         │  │         │
└─────────┘            └─────────┘     └─────────┘  └─────────┘
```

### Key Features

#### 1. Analyst Agents (4 specialized agents)
- **Fundamental Analyst**: Financial statements, ratios, DCF valuation
- **Technical Analyst**: Chart patterns, indicators (MACD, RSI, Bollinger)
- **Sentiment Analyst**: Social media and market mood analysis
- **News Analyst**: Breaking news and event impact assessment

#### 2. Research Team (Bull/Bear + Deep Research)
- **Bull Researcher**: Advocates long positions, identifies catalysts
- **Bear Researcher**: Risk analysis, identifies headwinds
- **Debate Manager**: Orchestrates structured debates for balanced views
- **Deep Research Agent**: ReACT-based iterative investigation

#### 3. Trading & Portfolio Management
- **Trader Agent**: Order execution and timing optimization
- **Risk Manager**: VaR, volatility, position limits
- **Portfolio Manager**: Final decisions and rebalancing

---

## Installation

### Prerequisites

- Python 3.11 or higher
- Poetry (recommended) or pip
- Optional: Bloomberg Terminal access, Refinitiv credentials

### Quick Start

1. **Clone the repository**
```bash
git clone https://github.com/Demian-KOR/ai-trading-system.git
cd ai-trading-system
```

2. **Install dependencies**

Using Poetry (recommended):
```bash
poetry install
```

For premium data sources:
```bash
poetry install --extras "premium"
```

For all features including social sentiment:
```bash
poetry install --extras "all"
```

Using pip:
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your API keys
```

4. **Run the system**
```bash
poetry run ai-trading --help
```

Or with Python:
```bash
python -m src.main --help
```

---

## Configuration

### Required API Keys

At minimum, you need:
- **OpenAI API Key** (for LLM agents)

### Optional But Recommended

**Free Tier Available:**
- Alpha Vantage API (25 requests/day)
- NewsAPI (100 requests/day)
- Serper/SerpAPI (limited searches)

**Premium Data Sources:**
- Refinitiv/LSEG Data Library
- Bloomberg Terminal (via xbbg)
- Datastream

**Social Sentiment:**
- Twitter/X API
- Reddit API
- StockTwits

See `.env.example` for full configuration options.

---

## Usage

### Basic Stock Analysis

```python
from src.agents import TradingSystem

# Initialize the system
system = TradingSystem()

# Analyze a stock
result = await system.analyze_stock(
    ticker="AAPL",
    analysis_type="comprehensive"  # or "quick" or "deep_research"
)

print(result.recommendation)
print(result.confidence_score)
print(result.bull_case)
print(result.bear_case)
```

### Bull/Bear Debate

```python
# Run adversarial research debate
debate_result = await system.run_debate(
    ticker="TSLA",
    rounds=3,
    include_deep_research=True
)

print(debate_result.consensus)
print(debate_result.key_disagreements)
print(debate_result.risk_reward_ratio)
```

### Deep Research Investigation

```python
# Investigate complex hypothesis
research = await system.deep_research(
    question="How will AI chip demand affect NVIDIA's margins over next 12 months?",
    max_iterations=10
)

print(research.findings)
print(research.data_sources)
print(research.confidence_level)
```

### CLI Usage

```bash
# Quick analysis
poetry run ai-trading analyze AAPL

# Comprehensive analysis with debate
poetry run ai-trading analyze AAPL --comprehensive --debate

# Deep research
poetry run ai-trading research "Impact of Fed rate cuts on tech stocks"

# Portfolio management
poetry run ai-trading portfolio optimize --tickers AAPL,GOOGL,MSFT,NVDA

# Monitor mode
poetry run ai-trading monitor --watchlist my_watchlist.txt
```

---

## Project Structure

```
ai-trading-system/
├── src/
│   ├── agents/              # Agent implementations
│   │   ├── analyst/         # Analyst agents
│   │   ├── researcher/      # Bull/Bear researchers
│   │   ├── trader/          # Trading agent
│   │   ├── portfolio/       # Portfolio manager
│   │   ├── debate/          # Debate orchestration
│   │   └── deep_research/   # ReACT-based deep research
│   ├── data_sources/        # Data integration
│   │   ├── refinitiv/       # Refinitiv/Datastream
│   │   ├── bloomberg/       # Bloomberg (xbbg)
│   │   ├── openbb/          # OpenBB Platform
│   │   └── web/             # Web search & scraping
│   ├── models/              # Data models & schemas
│   ├── memory/              # State management
│   ├── utils/               # Utilities
│   ├── mcp_servers/         # MCP agent servers
│   └── main.py              # CLI entry point
├── tests/                   # Test suite
├── docs/                    # Documentation
│   └── PRD.md              # Product Requirements Doc
├── config/                  # Configuration files
├── notebooks/               # Jupyter notebooks
├── pyproject.toml          # Poetry dependencies
└── .env.example            # Environment template
```

---

## Data Sources

### Premium Sources (Optional)
| Source | Library | Features |
|--------|---------|----------|
| Refinitiv/LSEG | `refinitiv.data`, `pyDatastream` | Fundamentals, estimates, peer analysis |
| Bloomberg | `xbbg` | Real-time data, news, analytics |

### Open Source (Free)
| Source | Library | Features |
|--------|---------|----------|
| OpenBB | `openbb` | Market data, economic indicators |
| Yahoo Finance | `yfinance` | Historical prices, fundamentals |
| Alpha Vantage | API | Technical indicators, fundamentals |

### News & Sentiment
- NewsAPI, Bloomberg News, Reuters
- Twitter/X, Reddit, StockTwits
- Web scraping with attribution

All data points include source attribution for transparency and compliance.

---

## Development

### Setup Development Environment

```bash
# Install with development dependencies
poetry install --with dev

# Install pre-commit hooks
pre-commit install

# Run tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=src --cov-report=html

# Type checking
poetry run mypy src/

# Linting
poetry run ruff check src/

# Formatting
poetry run ruff format src/
```

### Running Tests

```bash
# All tests
poetry run pytest

# Specific test file
poetry run pytest tests/agents/test_analyst.py

# With coverage
poetry run pytest --cov=src --cov-report=term-missing

# Integration tests only
poetry run pytest -m integration
```

---

## Extending with MCP

The system is designed for extensibility via Model Context Protocol (MCP). Each agent can be deployed as an MCP server.

### Creating a Custom Agent

```python
from src.agents.base import BaseAgent
from src.mcp_servers import MCPServer

class CustomAnalystAgent(BaseAgent):
    async def analyze(self, ticker: str) -> Dict:
        # Your custom logic
        pass

# Deploy as MCP server
server = MCPServer(agent=CustomAnalystAgent())
server.run(host="localhost", port=8001)
```

See `docs/MCP_GUIDE.md` for detailed instructions (coming soon).

---

## Roadmap

### Phase 1: Foundation (✅ Complete)
- [x] Project structure
- [x] PRD documentation
- [x] Configuration setup
- [x] Basic LangGraph workflow

### Phase 2: Core Agents (🚧 In Progress)
- [ ] Analyst agents implementation
- [ ] Bull/Bear researcher agents
- [ ] Debate manager
- [ ] Basic data source integration

### Phase 3: Advanced Features (📋 Planned)
- [ ] Deep Research Agent (ReACT)
- [ ] Premium data integration (Refinitiv, Bloomberg)
- [ ] News & sentiment analysis
- [ ] Risk management agent

### Phase 4: MCP & Extensibility (📋 Planned)
- [ ] MCP server implementations
- [ ] Plugin system
- [ ] Custom agent framework

### Phase 5: Production Ready (📋 Planned)
- [ ] Comprehensive testing
- [ ] Performance optimization
- [ ] Security audit
- [ ] Deployment guides

---

## Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md) (coming soon) for details on:

- Code of Conduct
- Development workflow
- Testing requirements
- Pull request process

---

## Disclaimer

**IMPORTANT**: This system is for **educational and research purposes only**.

- **Not Financial Advice**: This software does not provide financial, investment, or trading advice.
- **No Guarantees**: Past performance does not guarantee future results.
- **Use at Your Own Risk**: Trading and investing involve substantial risk of loss.
- **Not for Live Trading**: Do not use for actual trading without thorough testing and professional consultation.
- **Regulatory Compliance**: Ensure compliance with all applicable financial regulations in your jurisdiction.

Always consult with qualified financial professionals before making investment decisions.

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Acknowledgments

This project draws inspiration from:

- [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund) by virattt - Multi-agent portfolio management architecture
- [TradingAgents](https://github.com/TauricResearch/TradingAgents) by TauricResearch - Bull/Bear debate system
- [AITradingCrew](https://github.com/philippe-ostiguy/AITradingCrew) by philippe-ostiguy - Sentiment analysis approach
- [LangGraph](https://github.com/langchain-ai/langgraph) by LangChain - Agent orchestration framework
- [OpenBB](https://github.com/OpenBB-finance/OpenBB) - Open-source financial data platform

Special thanks to the open-source community for making institutional-grade AI trading systems accessible.

---

## Contact & Support

- **Issues**: [GitHub Issues](https://github.com/Demian-KOR/ai-trading-system/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Demian-KOR/ai-trading-system/discussions)
- **Documentation**: [Full Docs](docs/) (coming soon)

---

**Made with ❤️ using LangGraph and Claude**
