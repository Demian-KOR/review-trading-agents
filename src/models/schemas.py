"""
Data models and schemas for the AI Trading System.
"""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, field_validator


class AnalysisType(str, Enum):
    """Type of analysis to perform."""

    QUICK = "quick"
    COMPREHENSIVE = "comprehensive"
    DEEP_RESEARCH = "deep_research"


class Recommendation(str, Enum):
    """Trading recommendation."""

    STRONG_BUY = "strong_buy"
    BUY = "buy"
    HOLD = "hold"
    SELL = "sell"
    STRONG_SELL = "strong_sell"


class DataSource(str, Enum):
    """Available data sources."""

    REFINITIV = "refinitiv"
    BLOOMBERG = "bloomberg"
    OPENBB = "openbb"
    YFINANCE = "yfinance"
    ALPHA_VANTAGE = "alpha_vantage"
    WEB_SEARCH = "web_search"
    NEWS_API = "news_api"
    TWITTER = "twitter"
    REDDIT = "reddit"


class AgentType(str, Enum):
    """Types of agents in the system."""

    # Layer 1: Deep Research & Analysis
    FUNDAMENTAL_ANALYST = "fundamental_analyst"
    TECHNICAL_ANALYST = "technical_analyst"
    SENTIMENT_ANALYST = "sentiment_analyst"
    NEWS_ANALYST = "news_analyst"
    BULL_RESEARCHER = "bull_researcher"
    BEAR_RESEARCHER = "bear_researcher"
    DEBATE_MANAGER = "debate_manager"
    DEEP_RESEARCH = "deep_research"
    RISK_ANALYST = "risk_analyst"

    # Layer 2: Legendary Investors
    WARREN_BUFFETT = "warren_buffett"
    CHARLIE_MUNGER = "charlie_munger"
    PETER_LYNCH = "peter_lynch"
    BENJAMIN_GRAHAM = "benjamin_graham"
    PHILIP_FISHER = "philip_fisher"
    MICHAEL_BURRY = "michael_burry"
    CATHIE_WOOD = "cathie_wood"
    BILL_ACKMAN = "bill_ackman"
    STANLEY_DRUCKENMILLER = "stanley_druckenmiller"
    MOHNISH_PABRAI = "mohnish_pabrai"
    RAKESH_JHUNJHUNWALA = "rakesh_jhunjhunwala"
    ASWATH_DAMODARAN = "aswath_damodaran"
    INVESTOR_DEBATE_MANAGER = "investor_debate_manager"

    # Layer 3: Portfolio Management
    TRADER = "trader"
    RISK_MANAGER = "risk_manager"
    PORTFOLIO_MANAGER = "portfolio_manager"


class InvestorPhilosophy(str, Enum):
    """Investment philosophy categories."""

    VALUE = "value"
    GROWTH = "growth"
    GARP = "garp"  # Growth at reasonable price
    QUALITY = "quality"
    CONTRARIAN = "contrarian"
    ACTIVIST = "activist"
    MACRO = "macro"
    INNOVATION = "innovation"


class PortfolioAction(str, Enum):
    """Portfolio decision actions."""

    INCREASE = "increase"  # Increase weight
    DECREASE = "decrease"  # Decrease weight
    HOLD = "hold"  # Maintain current weight
    EXIT = "exit"  # Sell completely
    ADD_NEW = "add_new"  # New position


class IdentifierType(str, Enum):
    """Security identifier types."""

    ISIN = "isin"
    TICKER = "ticker"
    RIC = "ric"
    SEDOL = "sedol"
    CUSIP = "cusip"


# =============================================================================
# Data Attribution
# =============================================================================


class DataAttribution(BaseModel):
    """Attribution for a data point."""

    source: DataSource
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    url: Optional[str] = None
    confidence: float = Field(ge=0.0, le=1.0, default=1.0)


# =============================================================================
# Financial Data Models
# =============================================================================


class PriceData(BaseModel):
    """Stock price data."""

    ticker: str
    price: float
    change: float
    change_percent: float
    volume: int
    timestamp: datetime
    attribution: DataAttribution


class FundamentalData(BaseModel):
    """Fundamental analysis data."""

    ticker: str
    market_cap: Optional[float] = None
    pe_ratio: Optional[float] = None
    pb_ratio: Optional[float] = None
    dividend_yield: Optional[float] = None
    eps: Optional[float] = None
    revenue: Optional[float] = None
    revenue_growth: Optional[float] = None
    profit_margin: Optional[float] = None
    roe: Optional[float] = None
    debt_to_equity: Optional[float] = None
    current_ratio: Optional[float] = None
    free_cash_flow: Optional[float] = None
    analyst_rating: Optional[str] = None
    price_target: Optional[float] = None
    attribution: DataAttribution
    raw_data: Dict[str, Any] = Field(default_factory=dict)


class TechnicalData(BaseModel):
    """Technical analysis data."""

    ticker: str
    sma_20: Optional[float] = None
    sma_50: Optional[float] = None
    sma_200: Optional[float] = None
    rsi: Optional[float] = None
    macd: Optional[float] = None
    macd_signal: Optional[float] = None
    bollinger_upper: Optional[float] = None
    bollinger_lower: Optional[float] = None
    support_level: Optional[float] = None
    resistance_level: Optional[float] = None
    trend: Optional[str] = None  # "bullish", "bearish", "neutral"
    attribution: DataAttribution
    raw_data: Dict[str, Any] = Field(default_factory=dict)


class SentimentData(BaseModel):
    """Sentiment analysis data."""

    ticker: str
    overall_sentiment: float = Field(ge=-1.0, le=1.0)  # -1 (bearish) to +1 (bullish)
    sentiment_label: str  # "positive", "negative", "neutral"
    news_sentiment: Optional[float] = None
    social_sentiment: Optional[float] = None
    volume_mentions: int = 0
    trending_score: float = Field(ge=0.0, le=1.0, default=0.0)
    key_topics: List[str] = Field(default_factory=list)
    attribution: DataAttribution


class NewsItem(BaseModel):
    """News article or event."""

    title: str
    summary: str
    url: Optional[str] = None
    source: str
    published_at: datetime
    sentiment: Optional[float] = None
    impact_score: float = Field(ge=0.0, le=1.0, default=0.5)
    tickers_mentioned: List[str] = Field(default_factory=list)


class NewsData(BaseModel):
    """News analysis data."""

    ticker: str
    articles: List[NewsItem]
    overall_sentiment: float = Field(ge=-1.0, le=1.0)
    major_events: List[str] = Field(default_factory=list)
    attribution: DataAttribution


# =============================================================================
# Agent Output Models
# =============================================================================


class AnalystOutput(BaseModel):
    """Base output from analyst agents."""

    agent_type: AgentType
    ticker: str
    analysis: str
    confidence: float = Field(ge=0.0, le=1.0)
    key_findings: List[str] = Field(default_factory=list)
    data_sources_used: List[DataSource] = Field(default_factory=list)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    raw_data: Dict[str, Any] = Field(default_factory=dict)


class FundamentalAnalysis(AnalystOutput):
    """Fundamental analyst output."""

    agent_type: AgentType = Field(default=AgentType.FUNDAMENTAL_ANALYST)
    fundamental_data: Optional[FundamentalData] = None
    valuation_summary: str = ""
    financial_health_score: float = Field(ge=0.0, le=1.0)
    growth_score: float = Field(ge=0.0, le=1.0)


class TechnicalAnalysis(AnalystOutput):
    """Technical analyst output."""

    agent_type: AgentType = Field(default=AgentType.TECHNICAL_ANALYST)
    technical_data: Optional[TechnicalData] = None
    chart_patterns: List[str] = Field(default_factory=list)
    signals: List[str] = Field(default_factory=list)
    trend_strength: float = Field(ge=0.0, le=1.0)


class SentimentAnalysis(AnalystOutput):
    """Sentiment analyst output."""

    agent_type: AgentType = Field(default=AgentType.SENTIMENT_ANALYST)
    sentiment_data: Optional[SentimentData] = None
    momentum_score: float = Field(ge=0.0, le=1.0)


class NewsAnalysis(AnalystOutput):
    """News analyst output."""

    agent_type: AgentType = Field(default=AgentType.NEWS_ANALYST)
    news_data: Optional[NewsData] = None
    event_impact_summary: str = ""


# =============================================================================
# Research & Debate Models
# =============================================================================


class ResearchCase(BaseModel):
    """Bull or Bear research case."""

    stance: str  # "bull" or "bear"
    thesis: str
    key_arguments: List[str]
    supporting_evidence: List[str]
    risk_factors: List[str]
    price_target: Optional[float] = None
    time_horizon: str = "12 months"
    confidence: float = Field(ge=0.0, le=1.0)


class DebateRound(BaseModel):
    """Single round of debate."""

    round_number: int
    bull_argument: str
    bear_argument: str
    bull_rebuttal: Optional[str] = None
    bear_rebuttal: Optional[str] = None


class DebateResult(BaseModel):
    """Result of bull/bear debate."""

    ticker: str
    rounds: List[DebateRound]
    bull_case: ResearchCase
    bear_case: ResearchCase
    consensus_view: str
    key_disagreements: List[str]
    risk_reward_ratio: float
    final_recommendation: Recommendation
    confidence: float = Field(ge=0.0, le=1.0)
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class DeepResearchStep(BaseModel):
    """Single step in deep research iteration."""

    step_number: int
    thought: str
    action: str
    observation: str
    reflection: str


class DeepResearchReport(BaseModel):
    """Deep research investigation report."""

    question: str
    hypothesis: str
    investigation_steps: List[DeepResearchStep]
    findings: List[str]
    conclusion: str
    confidence: float = Field(ge=0.0, le=1.0)
    data_sources: List[DataAttribution]
    limitations: List[str] = Field(default_factory=list)
    timestamp: datetime = Field(default_factory=datetime.utcnow)


# =============================================================================
# Layer 2: Legendary Investor Models
# =============================================================================


class LegendaryInvestorProfile(BaseModel):
    """Profile of a legendary investor agent."""

    name: str
    agent_type: AgentType
    philosophy: InvestorPhilosophy
    description: str
    key_principles: List[str]
    favorite_metrics: List[str]
    typical_holding_period: str
    risk_tolerance: str  # "low", "medium", "high"
    concentration_preference: str  # "concentrated", "diversified"


class InvestorAnalysis(BaseModel):
    """Analysis from a single legendary investor."""

    investor_name: str
    agent_type: AgentType
    ticker: str

    # Analysis based on investor's philosophy
    recommendation: Recommendation
    confidence: float = Field(ge=0.0, le=1.0)
    reasoning: str
    key_points: List[str]

    # Investor-specific insights
    alignment_with_philosophy: float = Field(ge=0.0, le=1.0)  # How well stock fits their style
    price_target: Optional[float] = None
    position_size_recommendation: Optional[float] = None  # % of portfolio
    time_horizon: str = "medium"  # "short", "medium", "long"

    # What they liked/disliked
    strengths: List[str] = Field(default_factory=list)
    weaknesses: List[str] = Field(default_factory=list)
    deal_breakers: List[str] = Field(default_factory=list)

    # Metadata
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    layer1_data_used: bool = True  # Did they use Layer 1 research?


class InvestorDebateRound(BaseModel):
    """Single round in investor council debate."""

    round_number: int
    participants: List[str]  # Investor names
    topic: str  # What they're debating
    arguments: Dict[str, str]  # investor_name -> argument
    rebuttals: Dict[str, str] = Field(default_factory=dict)  # investor_name -> rebuttal


class InvestorCouncilResult(BaseModel):
    """Result from legendary investor council."""

    ticker: str
    investor_analyses: List[InvestorAnalysis]

    # Debate results
    debate_rounds: List[InvestorDebateRound] = Field(default_factory=list)

    # Consensus building
    bullish_investors: List[str]  # Names of bullish investors
    bearish_investors: List[str]  # Names of bearish investors
    neutral_investors: List[str]  # Names of neutral investors

    # Aggregated views
    consensus_recommendation: Recommendation
    consensus_confidence: float = Field(ge=0.0, le=1.0)
    consensus_reasoning: str

    # Dissenting views
    dissenting_views: List[Dict[str, Any]] = Field(default_factory=list)
    key_disagreements: List[str] = Field(default_factory=list)

    # Meta-analysis
    philosophy_breakdown: Dict[str, int]  # philosophy -> count of investors
    avg_price_target: Optional[float] = None
    price_target_range: Optional[Dict[str, float]] = None  # min, max, median

    timestamp: datetime = Field(default_factory=datetime.utcnow)


# =============================================================================
# Portfolio Models
# =============================================================================


class PortfolioHolding(BaseModel):
    """Single holding in a portfolio."""

    ticker: str
    identifier_type: IdentifierType
    identifier: str

    # Position details
    shares: Optional[int] = None
    weight: Optional[float] = None  # % of portfolio
    market_value: Optional[float] = None
    cost_basis: Optional[float] = None

    # Optional metadata
    sector: Optional[str] = None
    country: Optional[str] = None
    acquisition_date: Optional[datetime] = None

    @field_validator("ticker")
    @classmethod
    def validate_ticker(cls, v: str) -> str:
        """Validate and normalize ticker symbol."""
        return v.upper().strip()


class Portfolio(BaseModel):
    """Portfolio definition."""

    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    holdings: List[PortfolioHolding]

    # Portfolio-level metrics
    total_value: Optional[float] = None
    cash_weight: float = 0.0

    # Metadata
    as_of_date: datetime = Field(default_factory=datetime.utcnow)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    @property
    def tickers(self) -> List[str]:
        """Get list of all tickers in portfolio."""
        return [h.ticker for h in self.holdings]

    @property
    def total_weight(self) -> float:
        """Calculate total weight of all holdings."""
        return sum(h.weight for h in self.holdings if h.weight is not None)


class PortfolioDecision(BaseModel):
    """Decision for a single holding in portfolio."""

    ticker: str
    current_weight: Optional[float] = None
    current_shares: Optional[int] = None

    # Decision
    action: PortfolioAction
    recommended_weight: Optional[float] = None
    recommended_shares: Optional[int] = None

    # Reasoning
    reasoning: str
    key_factors: List[str] = Field(default_factory=list)

    # Risk considerations
    risk_score: float = Field(ge=0.0, le=1.0)
    risk_factors: List[str] = Field(default_factory=list)

    # Layer inputs
    layer1_recommendation: Optional[Recommendation] = None
    layer2_consensus: Optional[Recommendation] = None

    timestamp: datetime = Field(default_factory=datetime.utcnow)


class PortfolioRebalancingPlan(BaseModel):
    """Complete rebalancing plan for a portfolio."""

    portfolio_id: str
    portfolio_name: str

    # Current state
    current_holdings: List[PortfolioHolding]
    current_total_value: float

    # Decisions
    decisions: List[PortfolioDecision]

    # New positions to add
    new_positions: List[PortfolioDecision] = Field(default_factory=list)

    # Trade list
    trades: List[Dict[str, Any]] = Field(default_factory=list)  # Buy/Sell orders

    # Expected outcome
    expected_new_allocation: Dict[str, float]  # ticker -> weight
    expected_portfolio_metrics: Dict[str, float] = Field(default_factory=dict)

    # Reasoning
    rebalancing_rationale: str
    key_changes: List[str] = Field(default_factory=list)

    # Risk analysis
    current_sharpe: Optional[float] = None
    expected_sharpe: Optional[float] = None
    current_volatility: Optional[float] = None
    expected_volatility: Optional[float] = None

    timestamp: datetime = Field(default_factory=datetime.utcnow)


# =============================================================================
# Trading & Portfolio Models
# =============================================================================


class RiskMetrics(BaseModel):
    """Portfolio risk metrics."""

    ticker: str
    volatility: float
    beta: Optional[float] = None
    value_at_risk: Optional[float] = None  # VaR
    sharpe_ratio: Optional[float] = None
    max_drawdown: Optional[float] = None
    correlation_with_market: Optional[float] = None
    position_size_limit: float  # Maximum % of portfolio


class TradeRecommendation(BaseModel):
    """Trading recommendation."""

    ticker: str
    action: Recommendation
    quantity: Optional[int] = None
    entry_price: Optional[float] = None
    target_price: Optional[float] = None
    stop_loss: Optional[float] = None
    time_horizon: str = "medium"  # "short", "medium", "long"
    confidence: float = Field(ge=0.0, le=1.0)
    reasoning: str
    risk_reward_ratio: Optional[float] = None


class PortfolioAllocation(BaseModel):
    """Portfolio allocation recommendation."""

    allocations: Dict[str, float]  # ticker -> weight (%)
    expected_return: float
    expected_volatility: float
    sharpe_ratio: float
    reasoning: str
    rebalancing_needed: bool = False
    timestamp: datetime = Field(default_factory=datetime.utcnow)


# =============================================================================
# System State Models
# =============================================================================


class LayerConfig(BaseModel):
    """Configuration for which layers to use."""

    layer1_enabled: bool = True
    layer2_enabled: bool = True  # Legendary investors
    layer3_enabled: bool = True

    # Layer 2 specific config
    layer2_mode: str = "full"  # "full", "value_only", "growth_only", "custom"
    enabled_investors: Optional[List[AgentType]] = None  # If None, use all
    investor_debate_enabled: bool = True
    investor_debate_rounds: int = 3


class AnalysisRequest(BaseModel):
    """Request for stock analysis."""

    # Stock/Portfolio to analyze
    ticker: Optional[str] = None  # For single stock analysis
    portfolio: Optional[Portfolio] = None  # For portfolio analysis
    tickers: Optional[List[str]] = None  # For multi-stock analysis

    # Analysis configuration
    analysis_type: AnalysisType = AnalysisType.COMPREHENSIVE
    layer_config: LayerConfig = Field(default_factory=LayerConfig)

    # Layer 1 options
    include_layer1_debate: bool = True  # Bull/Bear debate
    include_deep_research: bool = False
    deep_research_question: Optional[str] = None

    # Context
    is_portfolio_rebalancing: bool = False
    is_new_position_evaluation: bool = False

    requested_at: datetime = Field(default_factory=datetime.utcnow)

    @field_validator("ticker")
    @classmethod
    def validate_ticker(cls, v: Optional[str]) -> Optional[str]:
        """Validate and normalize ticker symbol."""
        return v.upper().strip() if v else None

    def get_analysis_tickers(self) -> List[str]:
        """Get all tickers to analyze."""
        if self.ticker:
            return [self.ticker]
        elif self.tickers:
            return self.tickers
        elif self.portfolio:
            return self.portfolio.tickers
        return []


class AnalysisResult(BaseModel):
    """Final analysis result."""

    ticker: str
    analysis_type: AnalysisType
    recommendation: Recommendation
    confidence: float = Field(ge=0.0, le=1.0)

    # Layer 1: Analyst outputs
    fundamental_analysis: Optional[FundamentalAnalysis] = None
    technical_analysis: Optional[TechnicalAnalysis] = None
    sentiment_analysis: Optional[SentimentAnalysis] = None
    news_analysis: Optional[NewsAnalysis] = None

    # Layer 1: Research outputs
    debate_result: Optional[DebateResult] = None
    deep_research_report: Optional[DeepResearchReport] = None

    # Layer 2: Legendary investor outputs
    investor_council_result: Optional[InvestorCouncilResult] = None

    # Layer 3: Trading outputs
    trade_recommendation: Optional[TradeRecommendation] = None
    risk_metrics: Optional[RiskMetrics] = None
    portfolio_decision: Optional[PortfolioDecision] = None

    # Summary
    executive_summary: str
    bull_case_summary: str
    bear_case_summary: str
    layer2_consensus_summary: str = ""  # Summary from legendary investors
    key_risks: List[str]
    catalysts: List[str]

    # Which layers were used
    layers_used: List[str] = Field(default_factory=list)  # ["layer1", "layer2", "layer3"]

    # Metadata
    processing_time_seconds: float
    agents_used: List[AgentType]
    data_sources_used: List[DataSource]
    completed_at: datetime = Field(default_factory=datetime.utcnow)


# =============================================================================
# LangGraph State Model
# =============================================================================


class TradingSystemState(BaseModel):
    """State for LangGraph workflow."""

    # Request
    request: AnalysisRequest

    # Layer 1: Analyst outputs
    fundamental_analysis: Optional[FundamentalAnalysis] = None
    technical_analysis: Optional[TechnicalAnalysis] = None
    sentiment_analysis: Optional[SentimentAnalysis] = None
    news_analysis: Optional[NewsAnalysis] = None

    # Layer 1: Research outputs
    bull_case: Optional[ResearchCase] = None
    bear_case: Optional[ResearchCase] = None
    debate_result: Optional[DebateResult] = None
    deep_research_report: Optional[DeepResearchReport] = None

    # Layer 2: Legendary investor outputs
    investor_analyses: List[InvestorAnalysis] = Field(default_factory=list)
    investor_council_result: Optional[InvestorCouncilResult] = None

    # Layer 3: Trading outputs
    risk_metrics: Optional[RiskMetrics] = None
    trade_recommendation: Optional[TradeRecommendation] = None
    portfolio_decision: Optional[PortfolioDecision] = None

    # Portfolio-specific (if analyzing portfolio)
    portfolio: Optional[Portfolio] = None
    portfolio_rebalancing_plan: Optional[PortfolioRebalancingPlan] = None

    # Control flow
    next_agent: Optional[str] = None
    current_layer: int = 1  # 1, 2, or 3
    iteration_count: int = 0
    errors: List[str] = Field(default_factory=list)
    completed: bool = False

    # Metadata
    started_at: datetime = Field(default_factory=datetime.utcnow)
    data_sources_used: List[DataSource] = Field(default_factory=list)
    agents_executed: List[AgentType] = Field(default_factory=list)
    layers_executed: List[str] = Field(default_factory=list)

    class Config:
        """Pydantic config."""

        arbitrary_types_allowed = True
