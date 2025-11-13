# Product Requirements Document (PRD)
# AI Trading System - 3-Layer Agent-Based Investment Decision Platform

**Version:** 2.0
**Date:** 2025-11-10
**Status:** Draft
**Owner:** AI Trading System Team

---

## 1. Executive Summary

### 1.1 Product Vision
AI Trading System is an institutional-grade, 3-layer agent-based investment platform that combines deep research capabilities, legendary investor wisdom, and sophisticated portfolio management to deliver transparent, auditable investment decisions.

### 1.2 Problem Statement
Traditional trading systems lack:
- **Multi-layered analysis**: Deep research → Investment philosophy → Portfolio decisions
- **Legendary investor perspectives**: Warren Buffett, Peter Lynch, etc.
- **Flexible architecture**: Cannot easily add/remove agent layers
- **Portfolio-level decisions**: Only individual stock analysis, no portfolio optimization
- **Persistent knowledge**: Analysis results not stored for future reference
- **User-friendly interface**: Complex systems require technical expertise

### 1.3 Solution Overview
A **3-Layer LangGraph-based system** with flexible architecture:

**Layer 1: Deep Research & Analysis**
- Fundamental, Technical, Sentiment, News Analysts
- Bull/Bear Debate System
- Deep Research Agent (ReACT)

**Layer 2: Legendary Investor Council** (Optional, can be disabled)
- 12+ Legendary Investor Agents (Buffett, Lynch, Burry, etc.)
- Each investor analyzes using their unique philosophy
- Investor debate and consensus building
- Stores investment rationale in database

**Layer 3: Portfolio Management**
- Final decision-making authority
- Portfolio-level optimization
- Risk management and position sizing
- Excel portfolio import/export

**Key Innovation**: Layer 2 can be completely removed, allowing Layer 1 → Layer 3 direct workflow for faster analysis.

---

## 2. Three-Layer Architecture

### 2.1 Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                      User Interface Layer                        │
│         (Dashboard / CLI / API / Excel Import-Export)           │
└────────────────────────────┬────────────────────────────────────┘
                             │
                ┌────────────▼────────────┐
                │  Orchestration Engine   │
                │   (Layer Controller)    │
                │  - Enable/Disable Layers│
                │  - Agent Management     │
                └────────────┬────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌───────────────┐    ┌───────────────┐   ┌───────────────┐
│   LAYER 1     │    │   LAYER 2     │   │   LAYER 3     │
│ Deep Research │───▶│  Legendary    │──▶│  Portfolio    │
│  & Analysis   │    │  Investors    │   │  Management   │
│               │    │  (Optional)   │   │               │
│ • Analysts    │    │               │   │ • Portfolio   │
│ • Bull/Bear   │    │ • 12 Investors│   │   Manager     │
│ • Deep        │    │ • Debate      │   │ • Risk Mgr    │
│   Research    │    │ • Consensus   │   │ • Trade Exec  │
└───────┬───────┘    └───────┬───────┘   └───────┬───────┘
        │                    │                   │
        │              Can be disabled           │
        │                    │                   │
        └────────────────────┴───────────────────┘
                             │
                             ▼
                    ┌────────────────┐
                    │    Database    │
                    │  - Analyses    │
                    │  - Debates     │
                    │  - Decisions   │
                    │  - Portfolios  │
                    └────────────────┘
```

### 2.2 Layer 1: Deep Research & Analysis

**Purpose**: Gather comprehensive market intelligence through specialized agents and adversarial research.

**Agents** (9 total):
1. **Fundamental Analyst**: Financial statements, DCF valuation, growth metrics
2. **Technical Analyst**: Chart patterns, indicators (MACD, RSI, Bollinger)
3. **Sentiment Analyst**: Social media and market mood
4. **News Analyst**: Breaking news and event impact
5. **Bull Researcher**: Long case, catalysts, upside scenarios
6. **Bear Researcher**: Short case, risks, downside scenarios
7. **Debate Manager**: Orchestrates bull/bear structured debate
8. **Deep Research Agent**: ReACT-based iterative investigation
9. **Risk Analyst**: Portfolio risk, VaR, volatility

**Output**: Comprehensive research report with:
- Analyst findings (fundamental, technical, sentiment, news)
- Bull case vs Bear case with debate transcript
- Deep research insights (for complex questions)
- Risk assessment

**Database Storage**: All analyses stored with timestamps for historical reference.

### 2.3 Layer 2: Legendary Investor Council (Optional)

**Purpose**: Apply proven investment philosophies from legendary investors to Layer 1 research.

**Legendary Investor Agents** (12+):
1. **Warren Buffett**: Value investing, moat analysis, long-term quality
2. **Charlie Munger**: Mental models, quality at fair price
3. **Peter Lynch**: Growth at reasonable price (GARP), consumer trends
4. **Benjamin Graham**: Deep value, margin of safety
5. **Philip Fisher**: Quality growth, scuttlebutt method
6. **Michael Burry**: Contrarian value, deep research
7. **Cathie Wood**: Disruptive innovation, exponential growth
8. **Bill Ackman**: Activist investing, concentrated bets
9. **Stanley Druckenmiller**: Macro trends, timing
10. **Mohnish Pabrai**: Cloning ideas, low-risk high-return
11. **Rakesh Jhunjhunwala**: Emerging markets, long-term compounding
12. **Aswath Damodaran**: Valuation expert, DCF master

**How It Works**:
1. Each investor receives Layer 1 research report
2. Each investor conducts their own analysis based on philosophy
3. Each investor forms an opinion (Buy/Hold/Sell) with reasoning
4. Investors debate in a structured format
5. System synthesizes consensus and dissenting views

**Agent Philosophy Implementation**:
- Each agent has a system prompt embodying the investor's philosophy
- Custom tools for their specific methodology (e.g., Buffett's moat analysis)
- Historical decision patterns inform current analysis

**Flexibility**:
- **Enable All**: Full investor council debate
- **Select Subset**: Choose specific investors (e.g., only value investors)
- **Disable Completely**: Skip Layer 2, go directly to Layer 3

**Database Storage**:
- Each investor's analysis and reasoning
- Debate transcripts
- Consensus views over time

### 2.4 Layer 3: Portfolio Management

**Purpose**: Make final investment decisions at individual stock and portfolio levels.

**Agents** (3 total):
1. **Portfolio Manager**: Final decision authority, portfolio construction
2. **Risk Manager**: Position sizing, portfolio risk, compliance
3. **Trade Executor**: Order generation, timing, execution strategy

**Capabilities**:

**A. Individual Stock Analysis**
- Input: Single ticker
- Output: Buy/Hold/Sell decision for that stock
- Use case: "Should I add AAPL to my portfolio?"

**B. Portfolio Analysis & Rebalancing**
- Input: Excel file with current holdings (ISIN/Ticker/RIC + weights/shares)
- Process:
  1. Analyze all current holdings via Layer 1 (+ Layer 2 if enabled)
  2. For each position, decide: Increase/Decrease/Hold/Exit
  3. Suggest new positions to add (if provided watchlist)
  4. Optimize portfolio weights considering correlations
- Output: Rebalancing recommendations + trade list

**C. New Stock Evaluation**
- Input: Ticker not in current portfolio
- Process: Full Layer 1/2 analysis
- Output: Should we initiate a position? If yes, at what size?

**Excel Portfolio Format**:
```
| Identifier Type | Identifier | Shares | Weight | Market Value |
|-----------------|------------|--------|--------|--------------|
| ISIN            | US0378...  | 100    | 0.15   | $15,000      |
| Ticker          | GOOGL      | 50     | 0.12   | $12,000      |
| RIC             | MSFT.O     | 200    | 0.18   | $18,000      |
```

**Database Storage**:
- Portfolio snapshots over time
- Rebalancing decisions and rationale
- Performance tracking

---

## 3. Flexible Agent Orchestration

### 3.1 Agent Management System

**Requirements**:
- **Add Agents**: Easily add new analysts or investors
- **Remove Agents**: Disable specific agents without code changes
- **Enable/Disable Layers**: Toggle Layer 2 on/off
- **Configure Workflows**: Define which agents participate in analysis

**Configuration Example** (YAML/JSON):
```yaml
layers:
  layer1:
    enabled: true
    agents:
      - fundamental_analyst: enabled
      - technical_analyst: enabled
      - sentiment_analyst: enabled
      - news_analyst: enabled
      - bull_researcher: enabled
      - bear_researcher: enabled
      - debate_manager: enabled
      - deep_research: optional  # only for deep questions
      - risk_analyst: enabled

  layer2:
    enabled: true  # Can be set to false
    mode: full  # Options: full, value_only, growth_only, custom
    investors:
      - warren_buffett: enabled
      - peter_lynch: enabled
      - michael_burry: enabled
      # ... (can enable/disable individually)
    debate:
      enabled: true
      rounds: 3

  layer3:
    enabled: true
    agents:
      - portfolio_manager: enabled
      - risk_manager: enabled
      - trade_executor: enabled

workflows:
  quick_analysis:
    layers: [layer1, layer3]  # Skip Layer 2 for speed
    layer1_agents: [fundamental, technical]

  comprehensive_analysis:
    layers: [layer1, layer2, layer3]  # All layers

  value_investor_mode:
    layers: [layer1, layer2, layer3]
    layer2_mode: value_only  # Only Buffett, Graham, Burry, etc.
```

### 3.2 Dashboard Features

**Agent Management Page**:
- Visual representation of active agents
- Enable/disable toggles for each agent
- Layer activation controls
- Performance metrics per agent

**Workflow Builder**:
- Drag-and-drop workflow creation
- Save custom workflows
- Quick presets (Fast, Comprehensive, Value-focused, etc.)

**Analysis History**:
- Browse past analyses
- Compare recommendations over time
- Track accuracy of each agent/investor

---

## 4. Database Schema

### 4.1 Core Tables

**analyses**
```sql
CREATE TABLE analyses (
    id UUID PRIMARY KEY,
    ticker VARCHAR(20) NOT NULL,
    analysis_type VARCHAR(50),  -- quick, comprehensive, deep
    layer_config JSONB,  -- Which layers/agents were used
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    status VARCHAR(20),  -- completed, failed, in_progress
    INDEX(ticker, completed_at)
);
```

**layer1_results**
```sql
CREATE TABLE layer1_results (
    id UUID PRIMARY KEY,
    analysis_id UUID REFERENCES analyses(id),
    agent_type VARCHAR(50),  -- fundamental, technical, etc.
    output JSONB,  -- Agent's full output
    confidence FLOAT,
    data_sources JSONB,  -- List of data sources used
    created_at TIMESTAMP,
    INDEX(analysis_id, agent_type)
);
```

**layer2_investor_analyses**
```sql
CREATE TABLE layer2_investor_analyses (
    id UUID PRIMARY KEY,
    analysis_id UUID REFERENCES analyses(id),
    investor_name VARCHAR(50),  -- warren_buffett, peter_lynch, etc.
    recommendation VARCHAR(20),  -- strong_buy, buy, hold, sell, strong_sell
    reasoning TEXT,
    key_points JSONB,  -- Array of key arguments
    confidence FLOAT,
    price_target FLOAT,
    created_at TIMESTAMP,
    INDEX(analysis_id, investor_name)
);
```

**layer2_debates**
```sql
CREATE TABLE layer2_debates (
    id UUID PRIMARY KEY,
    analysis_id UUID REFERENCES analyses(id),
    participants JSONB,  -- Array of investor names
    rounds JSONB,  -- Array of debate rounds
    consensus_view TEXT,
    dissenting_views JSONB,
    created_at TIMESTAMP,
    INDEX(analysis_id)
);
```

**portfolios**
```sql
CREATE TABLE portfolios (
    id UUID PRIMARY KEY,
    name VARCHAR(100),
    description TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);
```

**portfolio_holdings**
```sql
CREATE TABLE portfolio_holdings (
    id UUID PRIMARY KEY,
    portfolio_id UUID REFERENCES portfolios(id),
    ticker VARCHAR(20),
    identifier_type VARCHAR(20),  -- ISIN, RIC, TICKER
    identifier VARCHAR(50),
    shares INT,
    weight FLOAT,
    market_value FLOAT,
    as_of_date DATE,
    INDEX(portfolio_id, as_of_date)
);
```

**portfolio_decisions**
```sql
CREATE TABLE portfolio_decisions (
    id UUID PRIMARY KEY,
    portfolio_id UUID REFERENCES portfolios(id),
    analysis_id UUID REFERENCES analyses(id),
    ticker VARCHAR(20),
    decision VARCHAR(20),  -- increase, decrease, hold, exit, add_new
    current_weight FLOAT,
    recommended_weight FLOAT,
    reasoning TEXT,
    created_at TIMESTAMP,
    INDEX(portfolio_id, created_at)
);
```

### 4.2 Historical Tracking

**performance_tracking**
```sql
CREATE TABLE performance_tracking (
    id UUID PRIMARY KEY,
    recommendation_id UUID,  -- Links to specific recommendation
    ticker VARCHAR(20),
    recommended_action VARCHAR(20),
    recommended_price FLOAT,
    recommended_at TIMESTAMP,
    actual_return_1d FLOAT,
    actual_return_1w FLOAT,
    actual_return_1m FLOAT,
    actual_return_3m FLOAT,
    was_correct BOOLEAN,  -- Did it move in predicted direction?
    contributing_agent VARCHAR(50),  -- Which agent made key contribution
    INDEX(ticker, recommended_at)
);
```

---

## 5. Data Sources & Integration

### 5.1 Data Source Priority Matrix

| Data Type | Primary | Secondary | Fallback |
|-----------|---------|-----------|----------|
| Price Data | Refinitiv | Bloomberg | OpenBB, yfinance |
| Fundamentals | Refinitiv | Bloomberg | OpenBB, SEC EDGAR |
| News | Bloomberg | Reuters | NewsAPI, Web Search |
| Sentiment | Twitter API | Reddit | StockTwits, Web |
| Estimates | Refinitiv | Bloomberg | Alpha Vantage |

### 5.2 Data Attribution
- Every data point includes source and timestamp
- Citation format: `[Source: Bloomberg, 2025-11-10 14:30 UTC]`
- Stored in database for compliance and auditability

---

## 6. Key Features & Requirements

### 6.1 Core Features

#### F-1: 3-Layer Flexible Analysis **[P0 - Critical]**
- Layer 1: Deep research with 9 specialized agents
- Layer 2: 12+ legendary investor perspectives (optional)
- Layer 3: Portfolio-level decision making
- Ability to enable/disable entire layers
- Configurable agent participation

#### F-2: Legendary Investor Agents **[P0 - Critical]**
- 12+ investor agents with distinct philosophies
- Each investor analyzes based on their methodology
- Investor council debate functionality
- Consensus and dissenting view synthesis
- Database storage of all investor opinions

#### F-3: Portfolio Management **[P0 - Critical]**
- Excel portfolio import (ISIN/Ticker/RIC support)
- Current holdings analysis
- Rebalancing recommendations (increase/decrease/hold/exit)
- New position evaluation
- Position sizing based on risk metrics
- Excel export of recommendations

#### F-4: Agent Management Dashboard **[P0 - Critical]**
- Visual agent status and configuration
- Enable/disable agents and layers
- Workflow builder (drag-and-drop)
- Performance metrics per agent
- Historical analysis browser

#### F-5: Database-Backed Knowledge Store **[P0 - Critical]**
- All analyses stored in PostgreSQL
- Layer 1, 2, 3 results separately stored
- Historical comparison capabilities
- Performance tracking and validation

#### F-6: Multi-Source Data Integration **[P0 - Critical]**
- Refinitiv, Bloomberg, OpenBB, yfinance
- Automatic fallback on source failures
- News and sentiment from multiple sources
- Data attribution and compliance

#### F-7: Deep Research Agent (ReACT) **[P1 - High]**
- Iterative investigation for complex questions
- Multi-step reasoning with self-reflection
- Tool use for data gathering
- Comprehensive report with citations

#### F-8: MCP Extensibility **[P1 - High]**
- Each agent deployable as MCP server
- Plugin system for custom agents
- Standardized agent interfaces

### 6.2 Non-Functional Requirements

#### NFR-1: Performance
- Quick analysis (Layer 1 + Layer 3): < 45 seconds
- Comprehensive (all layers): < 3 minutes
- Portfolio analysis (10 stocks): < 5 minutes

#### NFR-2: Scalability
- Support 100+ stocks in single portfolio
- Concurrent analyses for multiple users
- Distributed agent execution

#### NFR-3: Reliability
- Graceful degradation on data source failures
- Agent failure isolation (one agent failure doesn't stop workflow)
- Database transaction integrity

#### NFR-4: Usability
- Intuitive dashboard for non-technical users
- One-click Excel import/export
- Clear visualization of multi-layer decisions

---

## 7. Use Cases

### UC-1: Individual Stock Deep Dive
**Actor**: Analyst
**Scenario**: Researching NVDA for potential investment

**Flow**:
1. User requests comprehensive analysis for NVDA
2. **Layer 1**:
   - Analysts gather data (fundamental, technical, sentiment, news)
   - Bull researcher builds bullish case (AI chip demand, data center growth)
   - Bear researcher builds bearish case (valuation concerns, competition)
   - Debate manager runs 3-round debate
   - Deep research agent investigates "AI chip demand sustainability"
3. **Layer 2**:
   - Warren Buffett agent: "Hold - great business but too expensive"
   - Peter Lynch: "Buy - strong growth justifies P/E"
   - Michael Burry: "Sell - bubble concerns, mean reversion likely"
   - ... (10 more investors)
   - Investor debate: 7 bullish, 5 bearish
   - Consensus: "Cautious Buy with position size limits"
4. **Layer 3**:
   - Portfolio manager synthesizes: "Buy, but max 5% position"
   - Risk manager: "Volatility high, reduce size to 3%"
   - Final decision: **Buy at 3% portfolio weight**
5. All results stored in database
6. User receives detailed report + Excel summary

**Time**: ~2.5 minutes

---

### UC-2: Portfolio Rebalancing
**Actor**: Portfolio Manager
**Scenario**: Quarterly rebalancing of 15-stock portfolio

**Flow**:
1. User uploads `portfolio_Q4_2025.xlsx`:
   ```
   AAPL: 15% weight
   GOOGL: 12% weight
   MSFT: 10% weight
   ... (12 more stocks)
   ```
2. System triggers analysis for all 15 stocks
3. **For each stock, run Layer 1 + Layer 2 + Layer 3**:
   - AAPL: Recommendation "Hold at current weight"
   - GOOGL: Recommendation "Increase to 15%" (strong growth)
   - MSFT: Recommendation "Decrease to 7%" (slowing growth)
   - ... (12 more)
4. **Portfolio-level optimization**:
   - Check correlations
   - Rebalance to maintain diversification
   - Ensure sector limits
5. **Output**:
   - Rebalancing trade list (sell MSFT 30 shares, buy GOOGL 25 shares, etc.)
   - Updated portfolio Excel file
   - Detailed rationale for each change
6. Store portfolio snapshot and decisions in database

**Time**: ~4 minutes (15 stocks in parallel)

---

### UC-3: New Stock Evaluation for Existing Portfolio
**Actor**: Portfolio Manager
**Scenario**: Evaluating whether to add TSLA to existing portfolio

**Flow**:
1. User has current portfolio loaded
2. User requests analysis for TSLA (not currently held)
3. System notes: "TSLA not in current portfolio - evaluating for initial position"
4. **Layer 1 + Layer 2 + Layer 3 analysis** (same as UC-1)
5. **Layer 3 additional considerations**:
   - Portfolio currently has no auto exposure → adds diversification
   - TSLA high volatility → risk manager limits position to 2%
   - Portfolio already tech-heavy → suggests balancing with defensive stock
6. **Final decision**:
   - "Add TSLA at 2% weight"
   - "Consider reducing tech exposure elsewhere"
   - Trade: Buy 15 shares TSLA, Sell 10 shares AAPL
7. Store decision and rationale

**Time**: ~2 minutes

---

### UC-4: Quick Mode (Layer 2 Disabled)
**Actor**: Day Trader
**Scenario**: Fast analysis needed, skip legendary investors

**Flow**:
1. User sets configuration: `layer2: disabled`
2. Request analysis for AMD
3. **Layer 1**: Analysts + Bull/Bear debate (no deep research)
4. **Layer 3**: Direct decision from portfolio manager
5. **Output**: Buy/Hold/Sell with confidence
6. Time saved: ~1.5 minutes (vs 2.5 min comprehensive)

**Time**: ~45 seconds

---

### UC-5: Value Investor Mode
**Actor**: Value-focused Fund Manager
**Scenario**: Only want value investor perspectives

**Flow**:
1. User sets configuration:
   ```yaml
   layer2:
     mode: value_only
     investors: [warren_buffett, charlie_munger, benjamin_graham, michael_burry, mohnish_pabrai]
   ```
2. Request analysis for undervalued stock XYZ
3. **Layer 2**: Only 5 value investors participate (not Cathie Wood, etc.)
4. **Debate**: Focused on value metrics (P/E, P/B, FCF yield, moat)
5. **Output**: Value-oriented recommendation

---

## 8. Dashboard Specification

### 8.1 Dashboard Pages

#### Page 1: Analysis Request
- **Stock Analysis**: Enter ticker, select analysis type
- **Portfolio Upload**: Drag-and-drop Excel file
- **Configuration**: Quick toggles for layers and workflows

#### Page 2: Agent Management
- **Visual Layer Map**: Show all 3 layers with active agents
- **Agent Cards**: Each agent with enable/disable toggle
- **Performance Metrics**: Win rate, avg confidence, usage count
- **Layer Controls**: Master switches for Layer 2 on/off

#### Page 3: Analysis Results
- **Executive Summary**: Final recommendation with confidence
- **Layer 1 Insights**: Expandable sections for each analyst
- **Layer 2 Investor Votes**: Visual chart (7 Buy, 3 Hold, 2 Sell)
- **Layer 3 Decision**: Portfolio manager final call
- **Download Options**: PDF report, Excel summary

#### Page 4: Portfolio Manager
- **Current Holdings Table**: Editable table of current positions
- **Rebalancing View**: Side-by-side current vs recommended
- **Trade List**: Generated orders ready for execution
- **Performance Tracking**: Historical portfolio returns

#### Page 5: History & Analytics
- **Analysis History**: Searchable table of past analyses
- **Performance Dashboard**: Accuracy metrics per agent
- **Investor Leaderboard**: Which legendary investors perform best?
- **Comparison Tool**: Compare two analyses side-by-side

### 8.2 Technology Stack

**Frontend**:
- React + TypeScript
- TailwindCSS for styling
- Recharts for visualizations
- React Query for data fetching
- Drag-and-drop: react-dnd

**Backend API**:
- FastAPI (Python)
- WebSocket for real-time agent progress updates
- RESTful endpoints for CRUD operations

---

## 9. Technology Stack

### 9.1 Core Framework
- **Agent Framework**: LangGraph 1.0+
- **LLM Integration**: LangChain
- **Language**: Python 3.11+
- **Type Safety**: Pydantic 2.0+

### 9.2 LLM Models
- **Layer 1 Analysts**: GPT-4o-mini (cost-effective, fast)
- **Layer 2 Investors**: GPT-4o (better reasoning)
- **Deep Research**: o1-preview (deep thinking)
- **Alternatives**: Claude 3.5 Sonnet, local Ollama

### 9.3 Data Sources
- **Premium**: Refinitiv (refinitiv.data), Bloomberg (xbbg)
- **Open Source**: OpenBB, yfinance
- **News**: NewsAPI, Bloomberg News, web search
- **Sentiment**: Twitter, Reddit, StockTwits

### 9.4 Infrastructure
- **Database**: PostgreSQL (structured data)
- **Cache**: Redis (agent state, API responses)
- **Queue**: Celery + Redis (async agent execution)
- **Storage**: S3-compatible (analysis reports, Excel files)
- **Logging**: structlog + ELK stack
- **Monitoring**: Prometheus + Grafana

### 9.5 Frontend
- **Framework**: React + TypeScript
- **UI**: TailwindCSS, shadcn/ui components
- **State**: Zustand or Redux Toolkit
- **Charts**: Recharts, D3.js

---

## 10. Development Phases

### Phase 1: Foundation (Weeks 1-2) ✅
- [x] Project structure
- [x] Data models (3-layer architecture)
- [x] Configuration management
- [x] Database schema design
- [ ] Base agent class
- [ ] LangGraph state machine

### Phase 2: Layer 1 - Deep Research (Weeks 3-4)
- [ ] Analyst agents (fundamental, technical, sentiment, news)
- [ ] Bull/Bear researcher agents
- [ ] Debate manager
- [ ] Deep research agent (ReACT)
- [ ] Risk analyst
- [ ] OpenBB + yfinance integration

### Phase 3: Layer 3 - Portfolio Management (Week 5)
- [ ] Portfolio manager agent
- [ ] Risk manager agent
- [ ] Trade executor agent
- [ ] Excel parser (ISIN/Ticker/RIC support)
- [ ] Portfolio optimization logic

### Phase 4: Layer 2 - Legendary Investors (Weeks 6-7)
- [ ] Investor agent framework
- [ ] Implement 12 investor agents with unique prompts
- [ ] Investor debate system
- [ ] Consensus building logic
- [ ] Database integration for investor analyses

### Phase 5: Flexible Orchestration (Week 8)
- [ ] Layer enable/disable logic
- [ ] Workflow configuration system (YAML)
- [ ] Agent management API
- [ ] Performance tracking

### Phase 6: Dashboard (Weeks 9-10)
- [ ] React dashboard setup
- [ ] Agent management UI
- [ ] Analysis request interface
- [ ] Portfolio upload and visualization
- [ ] Real-time progress updates (WebSocket)
- [ ] History and analytics pages

### Phase 7: Premium Data Integration (Week 11)
- [ ] Refinitiv integration
- [ ] Bloomberg integration (if available)
- [ ] Multi-source fallback logic
- [ ] Data quality validation

### Phase 8: Testing & Optimization (Weeks 12-13)
- [ ] Unit tests (>80% coverage)
- [ ] Integration tests
- [ ] Performance optimization (parallel agents)
- [ ] Backtesting framework
- [ ] Load testing

### Phase 9: Documentation & Deployment (Week 14)
- [ ] API documentation
- [ ] User guide
- [ ] Video tutorials
- [ ] Docker deployment
- [ ] Cloud deployment guide (AWS/GCP)

---

## 11. Success Criteria

### 11.1 Launch Criteria
- [ ] All 3 layers operational
- [ ] At least 8 legendary investor agents implemented
- [ ] Portfolio management with Excel import/export
- [ ] Dashboard with agent management
- [ ] Database storage and retrieval working
- [ ] >80% test coverage
- [ ] Performance benchmarks met
- [ ] Security audit passed

### 11.2 Performance Targets
- Quick analysis (L1+L3): < 45 seconds
- Comprehensive (L1+L2+L3): < 3 minutes
- Portfolio (15 stocks): < 5 minutes
- System uptime: > 99%
- Agent success rate: > 95%

### 11.3 Accuracy Targets (Month 3)
- Directional accuracy: > 60%
- Portfolio Sharpe ratio: > 1.2
- User satisfaction: > 4.0/5.0

---

## 12. Risk Mitigation

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Layer 2 too slow | Medium | High | Parallel investor execution, caching |
| LLM costs too high | High | High | Use GPT-4o-mini for Layer 1, caching, prompt optimization |
| Data source API limits | Medium | Medium | Multi-source fallback, caching, rate limiting |
| Database performance | Low | Medium | Indexing, query optimization, read replicas |
| Complex UI confusing | Medium | High | User testing, iterative design, video tutorials |

---

## 13. Appendices

### 13.1 Legendary Investor Philosophies Summary

| Investor | Philosophy | Key Metrics | Holding Period |
|----------|-----------|-------------|----------------|
| Warren Buffett | Quality moat, long-term value | ROE, FCF, Moat width | Forever |
| Peter Lynch | GARP, consumer trends | PEG ratio, growth rate | 3-10 years |
| Benjamin Graham | Deep value, margin of safety | P/B, P/E, net-net | 2-5 years |
| Michael Burry | Contrarian value, deep research | P/B, special situations | 1-3 years |
| Cathie Wood | Disruptive innovation | TAM growth, tech adoption | 5-10 years |
| Bill Ackman | Activist, concentrated | ROIC, management quality | 3-5 years |

### 13.2 Excel Portfolio Format Specification

**Supported Identifier Types**:
- ISIN (International Securities Identification Number)
- Ticker (exchange-specific or generic)
- RIC (Reuters Instrument Code)
- SEDOL, CUSIP (future)

**Required Columns**:
- identifier_type
- identifier
- shares OR weight (at least one)
- market_value (optional, can be calculated)

**Optional Columns**:
- cost_basis
- sector
- country
- acquisition_date

---

**Document Control**
- **Version**: 2.0
- **Last Updated**: 2025-11-10
- **Changes from v1.0**:
  - Added 3-layer architecture
  - Added Layer 2 (Legendary Investors)
  - Added portfolio management features
  - Added database schema
  - Added dashboard specification
  - Added flexible orchestration system

