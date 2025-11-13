# AI Trading System - Architecture Documentation

**Version:** 2.0
**Last Updated:** 2025-11-10
**Status:** Design Phase

---

## Table of Contents

1. [Overview](#overview)
2. [3-Layer Architecture](#3-layer-architecture)
3. [Data Flow](#data-flow)
4. [Agent Design](#agent-design)
5. [Workflow Orchestration](#workflow-orchestration)
6. [Database Design](#database-design)
7. [Technology Stack](#technology-stack)

---

## Overview

AI Trading System is a sophisticated, multi-agent investment decision platform built on a **3-layer architecture**:

- **Layer 1**: Deep Research & Analysis
- **Layer 2**: Legendary Investor Council (Optional)
- **Layer 3**: Portfolio Management & Execution

The system is designed with **maximum flexibility**: users can enable/disable entire layers, select specific agents, and customize workflows based on their investment style and use case.

---

## 3-Layer Architecture

### High-Level Diagram

```
┌──────────────────────────────────────────────────────────┐
│              USER INTERFACE LAYER                        │
│  ┌────────────┐  ┌────────────┐  ┌──────────────────┐  │
│  │ Dashboard  │  │    CLI     │  │   API / Excel    │  │
│  └────────────┘  └────────────┘  └──────────────────┘  │
└──────────────────────┬───────────────────────────────────┘
                       │
┌──────────────────────▼───────────────────────────────────┐
│           ORCHESTRATION ENGINE                           │
│  ┌────────────────────────────────────────────────────┐ │
│  │  Workflow Controller (LangGraph)                   │ │
│  │  • Layer Router                                    │ │
│  │  • Agent Manager                                   │ │
│  │  • State Management                                │ │
│  └────────────────────────────────────────────────────┘ │
└──────────────────────┬───────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
┌───────────────┐ ┌──────────────┐ ┌──────────────┐
│   LAYER 1     │ │   LAYER 2    │ │   LAYER 3    │
│ Deep Research │ │  Legendary   │ │  Portfolio   │
│  & Analysis   │ │  Investors   │ │  Management  │
│               │ │  (Optional)  │ │              │
│ [9 Agents]    │ │ [12+ Agents] │ │  [3 Agents]  │
└───────┬───────┘ └──────┬───────┘ └──────┬───────┘
        │                │                │
        └────────────────┴────────────────┘
                       │
                       ▼
        ┌──────────────────────────────┐
        │     DATA SOURCE LAYER        │
        │  ┌────────┐  ┌────────┐     │
        │  │Refinitiv│ │Bloomberg│     │
        │  └────────┘  └────────┘     │
        │  ┌────────┐  ┌────────┐     │
        │  │ OpenBB │  │  Web   │     │
        │  └────────┘  └────────┘     │
        └──────────────┬───────────────┘
                       │
                       ▼
        ┌──────────────────────────────┐
        │  DATABASE & STORAGE          │
        │  • PostgreSQL (structured)   │
        │  • Redis (cache/state)       │
        │  • S3 (reports/files)        │
        └──────────────────────────────┘
```

---

## Layer 1: Deep Research & Analysis

### Purpose
Gather comprehensive market intelligence through specialized analysis and adversarial research.

### Agents (9 total)

#### Analyst Agents (4)
1. **Fundamental Analyst**
   - Financial statements, DCF valuation
   - Growth metrics, profitability ratios
   - Competitive position analysis

2. **Technical Analyst**
   - Chart patterns (head & shoulders, triangles, etc.)
   - Indicators (MACD, RSI, Bollinger Bands)
   - Support/resistance levels

3. **Sentiment Analyst**
   - Social media sentiment (Twitter, Reddit)
   - Market mood indicators
   - Momentum analysis

4. **News Analyst**
   - Breaking news aggregation
   - Event impact assessment
   - Timeline construction

#### Research Agents (4)
5. **Bull Researcher**
   - Builds bullish investment case
   - Identifies catalysts and upside drivers
   - Quantifies upside scenarios

6. **Bear Researcher**
   - Builds bearish investment case
   - Identifies risks and headwinds
   - Quantifies downside scenarios

7. **Debate Manager**
   - Orchestrates bull/bear structured debate
   - Synthesizes consensus and dissent
   - Ensures balanced perspective

8. **Deep Research Agent (ReACT)**
   - Iterative investigation for complex questions
   - Multi-step reasoning with tool use
   - Self-reflection and hypothesis refinement

#### Risk Agent (1)
9. **Risk Analyst**
   - VaR (Value at Risk) calculation
   - Volatility and correlation analysis
   - Position sizing recommendations

### Output
- Comprehensive research report
- Bull case vs Bear case
- Deep research insights (optional)
- Risk assessment

---

## Layer 2: Legendary Investor Council

### Purpose
Apply proven investment philosophies from legendary investors to Layer 1 research.

### Legendary Investors (12+)

| Investor | Philosophy | Key Focus |
|----------|-----------|-----------|
| Warren Buffett | Quality/Value | Moat, ROE, long-term value |
| Charlie Munger | Quality | Mental models, quality at fair price |
| Peter Lynch | GARP | Growth at reasonable price, PEG ratio |
| Benjamin Graham | Deep Value | Margin of safety, P/B < 0.67 |
| Philip Fisher | Quality Growth | Scuttlebutt, R&D, management |
| Michael Burry | Contrarian | Deep value, special situations |
| Cathie Wood | Innovation | Disruptive tech, exponential growth |
| Bill Ackman | Activist | ROIC, catalysts, concentrated |
| Stanley Druckenmiller | Macro | Trends, timing, inflection points |
| Mohnish Pabrai | Value | Low risk/high uncertainty, cloning |
| Rakesh Jhunjhunwala | Growth | Emerging markets, compounding |
| Aswath Damodaran | Valuation | DCF expert, intrinsic value |

### Process
1. Each investor receives Layer 1 research
2. Each analyzes stock through their unique lens
3. Each forms recommendation with reasoning
4. Investor council debate (3 rounds)
5. Consensus and dissenting views synthesized

### Flexibility
- **Enable All**: Full 12-investor council
- **Subset**: Select specific investors (e.g., only value investors)
- **Disable**: Skip Layer 2 entirely (direct Layer 1 → Layer 3)

### Output
- Individual investor analyses (12)
- Debate transcript
- Consensus recommendation
- Dissenting views
- Philosophy breakdown
- Price target range

---

## Layer 3: Portfolio Management

### Purpose
Make final investment decisions at stock and portfolio levels.

### Agents (3)

1. **Portfolio Manager**
   - Final decision authority
   - Portfolio construction
   - Trade-off analysis

2. **Risk Manager**
   - Position sizing
   - Portfolio risk metrics
   - Compliance checks

3. **Trade Executor**
   - Order generation
   - Timing optimization
   - Execution strategy

### Capabilities

#### A. Individual Stock Analysis
- Input: Single ticker
- Output: Buy/Hold/Sell with position size

#### B. Portfolio Rebalancing
- Input: Excel file with holdings
- Process: Analyze all holdings → recommend adjustments
- Output: Trade list + rebalancing plan

#### C. New Position Evaluation
- Input: Ticker not in portfolio
- Output: Should we add? At what size?

---

## Data Flow

### Single Stock Analysis Flow

```
1. User submits analysis request (ticker: AAPL)
   ↓
2. Orchestrator validates request → creates workflow
   ↓
3. LAYER 1 (parallel execution)
   ├─ Fundamental Analyst → gathers financials
   ├─ Technical Analyst → analyzes charts
   ├─ Sentiment Analyst → checks social media
   └─ News Analyst → aggregates news
   ↓
4. LAYER 1 (sequential)
   ├─ Bull Researcher → builds bull case
   ├─ Bear Researcher → builds bear case
   └─ Debate Manager → orchestrates debate
   ↓
5. LAYER 2 (parallel if enabled)
   ├─ Warren Buffett → analyzes via value lens
   ├─ Peter Lynch → analyzes via GARP lens
   ├─ ... (10 more investors in parallel)
   └─ Investor Debate Manager → synthesizes
   ↓
6. LAYER 3
   ├─ Risk Manager → calculates risk metrics
   ├─ Portfolio Manager → makes final call
   └─ Trade Executor → generates orders
   ↓
7. Results stored in database
   ↓
8. User receives comprehensive report
```

### Portfolio Rebalancing Flow

```
1. User uploads portfolio Excel file
   ↓
2. Parser extracts holdings (15 stocks)
   ↓
3. For EACH stock in parallel:
   ├─ Run Layer 1 analysis
   ├─ Run Layer 2 analysis (if enabled)
   └─ Store results
   ↓
4. LAYER 3: Portfolio-level analysis
   ├─ Risk Manager → portfolio risk metrics
   ├─ Portfolio Manager → position decisions
   │   ├─ AAPL: Hold (maintain weight)
   │   ├─ GOOGL: Increase to 15%
   │   ├─ MSFT: Decrease to 7%
   │   └─ ... (12 more)
   ├─ Optimization: correlations, sectors
   └─ Trade Executor → trade list generation
   ↓
5. Output:
   ├─ Rebalancing plan
   ├─ Trade list (Excel)
   └─ Expected metrics (Sharpe, volatility)
```

---

## Agent Design

### Base Agent Interface

All agents implement a common interface:

```python
class BaseAgent(ABC):
    agent_type: AgentType
    layer: int  # 1, 2, or 3

    @abstractmethod
    async def analyze(self, state: TradingSystemState) -> AgentOutput:
        """Main analysis method."""
        pass

    async def get_context(self, state: TradingSystemState) -> Dict:
        """Get relevant context from state."""
        pass

    def should_execute(self, state: TradingSystemState) -> bool:
        """Determine if agent should run based on config."""
        pass
```

### Agent Lifecycle

```
1. **Initialization**
   - Load configuration
   - Initialize LLM connections
   - Prepare system prompts

2. **Execution**
   - Receive state from orchestrator
   - Extract relevant context
   - Perform analysis (LLM call + tools)
   - Structure output

3. **State Update**
   - Add results to state
   - Update metadata (data sources, timing)
   - Determine next agent

4. **Persistence**
   - Store results in database
   - Cache for future reference
```

### LangGraph Node Design

```python
def fundamental_analyst_node(state: TradingSystemState) -> TradingSystemState:
    """Layer 1: Fundamental Analyst Agent."""
    agent = FundamentalAnalystAgent()

    if not agent.should_execute(state):
        return state

    # Execute analysis
    result = await agent.analyze(state)

    # Update state
    state.fundamental_analysis = result
    state.agents_executed.append(AgentType.FUNDAMENTAL_ANALYST)

    return state
```

---

## Workflow Orchestration

### LangGraph State Machine

```python
from langgraph.graph import StateGraph, END

# Define workflow graph
workflow = StateGraph(TradingSystemState)

# Layer 1 nodes
workflow.add_node("fundamental_analyst", fundamental_analyst_node)
workflow.add_node("technical_analyst", technical_analyst_node)
# ... more Layer 1 agents

# Layer 2 nodes (conditional)
workflow.add_node("investor_council", investor_council_node)

# Layer 3 nodes
workflow.add_node("portfolio_manager", portfolio_manager_node)

# Define edges (routing logic)
workflow.add_conditional_edges(
    "layer1_complete",
    route_to_layer2_or_layer3,
    {
        "layer2": "investor_council",
        "layer3": "portfolio_manager"
    }
)

# Compile
app = workflow.compile()
```

### Routing Logic

```python
def route_to_layer2_or_layer3(state: TradingSystemState) -> str:
    """Decide whether to go to Layer 2 or skip to Layer 3."""
    if state.request.layer_config.layer2_enabled:
        return "layer2"
    else:
        return "layer3"
```

### Workflow Controller

```python
class WorkflowController:
    def __init__(self, workflow_name: str):
        self.config = load_workflow_config(workflow_name)
        self.graph = build_langgraph(self.config)

    async def execute(self, request: AnalysisRequest) -> AnalysisResult:
        # Initialize state
        state = TradingSystemState(request=request)

        # Run workflow
        final_state = await self.graph.ainvoke(state)

        # Build result
        result = build_analysis_result(final_state)

        # Store in database
        await store_analysis(result)

        return result
```

---

## Database Design

### Schema Overview

```
Core Tables:
├── analyses                 # Main analysis records
├── layer1_results           # Layer 1 agent outputs
├── layer1_debates           # Bull/Bear debates
├── deep_research_reports    # Deep research outputs
├── layer2_investor_analyses # Individual investor analyses
├── layer2_debates           # Investor council debates
├── portfolios               # Portfolio definitions
├── portfolio_holdings       # Holdings within portfolios
├── portfolio_decisions      # Layer 3 decisions
├── rebalancing_plans        # Rebalancing recommendations
└── performance_tracking     # Track accuracy over time
```

### Key Relationships

```
analyses (1) ──┬── (N) layer1_results
               ├── (1) layer1_debates
               ├── (1) deep_research_reports
               ├── (N) layer2_investor_analyses
               └── (1) layer2_debates

portfolios (1) ──┬── (N) portfolio_holdings
                 ├── (N) portfolio_decisions
                 └── (N) rebalancing_plans
```

### Indexing Strategy

- **analyses**: (ticker, completed_at DESC) for recent analyses
- **layer1_results**: (analysis_id, agent_type) for quick lookup
- **layer2_investor_analyses**: (analysis_id, investor_name) for debates
- **portfolio_decisions**: (portfolio_id, created_at DESC) for history

---

## Technology Stack

### Core Framework
- **LangGraph 1.0+**: Agent orchestration
- **LangChain**: LLM integration
- **Python 3.11+**: Main language
- **Pydantic 2.0+**: Data validation

### LLMs
- **GPT-4o-mini**: Layer 1 analysts (cost-effective)
- **GPT-4o**: Layer 2 investors (better reasoning)
- **o1-preview**: Deep research (deep thinking)

### Data Sources
- **Premium**: Refinitiv, Bloomberg
- **Open-Source**: OpenBB, yfinance
- **News**: NewsAPI, web scraping
- **Sentiment**: Twitter, Reddit APIs

### Infrastructure
- **Database**: PostgreSQL 15+
- **Cache**: Redis 7+
- **Queue**: Celery + Redis
- **API**: FastAPI
- **Frontend**: React + TypeScript

### Deployment
- **Containerization**: Docker + Docker Compose
- **Orchestration**: Kubernetes (optional)
- **CI/CD**: GitHub Actions
- **Cloud**: AWS / GCP / Azure

---

## Extension Points

### 1. Adding New Agents

```python
# Create new agent class
class MyCustomAnalyst(BaseAgent):
    agent_type = AgentType.MY_CUSTOM_ANALYST
    layer = 1

    async def analyze(self, state: TradingSystemState) -> AnalystOutput:
        # Custom analysis logic
        pass

# Register in workflow config
workflows.yaml:
  layer1:
    agents:
      my_custom_analyst: true
```

### 2. Adding New Legendary Investors

```python
# Add to legendary_investors.py
LEGENDARY_INVESTORS[AgentType.NEW_INVESTOR] = LegendaryInvestorProfile(
    name="New Investor",
    philosophy=InvestorPhilosophy.VALUE,
    # ... profile details
)
```

### 3. Creating Custom Workflows

```yaml
# In workflows.yaml
workflows:
  my_custom_workflow:
    name: "My Custom Workflow"
    layer_config:
      layer1:
        enabled: true
        agents:
          fundamental_analyst: true
          # ... custom selection
```

### 4. MCP Server Deployment

Each agent can be deployed as a standalone MCP server:

```python
from src.mcp_servers import MCPServer

server = MCPServer(agent=FundamentalAnalystAgent())
server.run(host="localhost", port=8001)
```

---

## Performance Considerations

### Parallelization
- **Layer 1 analysts**: Run 4-5 in parallel
- **Layer 2 investors**: Run 6-8 in parallel
- **Bottlenecks**: Sequential debate phases

### Caching Strategy
- **Data sources**: 1-hour TTL for market data
- **Layer 1 results**: 24-hour TTL
- **Layer 2 analyses**: 7-day TTL (investor opinions stable)

### Estimated Timing

| Workflow | Layer 1 | Layer 2 | Layer 3 | Total |
|----------|---------|---------|---------|-------|
| Quick | 30s | - | 15s | **45s** |
| Comprehensive | 60s | 90s | 30s | **180s** |
| Value Investor | 50s | 50s | 20s | **120s** |
| Portfolio (15 stocks) | 90s | 150s | 60s | **300s** |

---

## Security & Compliance

### Data Protection
- API keys encrypted at rest
- Secure credential storage (AWS Secrets Manager / HashiCorp Vault)
- Database encryption (TDE)

### Audit Trail
- Every analysis logged with full context
- Data source attribution for compliance
- User actions tracked

### Access Control
- Role-based access (RBAC)
- API authentication (JWT tokens)
- Rate limiting

---

## Future Enhancements

### Phase 2
- Real-time monitoring and alerts
- Backtesting framework
- Performance attribution

### Phase 3
- Mobile application
- Natural language interface ("What does Warren Buffett think about AAPL?")
- Automated trading (with extensive safeguards)

### Phase 4
- Multi-asset class support (crypto, bonds, commodities)
- Global market coverage
- Alternative data integration

---

**Document Version**: 2.0
**Last Updated**: 2025-11-10
**Next Review**: 2025-11-24
