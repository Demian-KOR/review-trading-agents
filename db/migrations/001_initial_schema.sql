-- ============================================================================
-- AI Trading System - Database Schema
-- Version: 1.0
-- Description: Initial schema for 3-layer agent trading system
-- ============================================================================

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ============================================================================
-- Core Analysis Tables
-- ============================================================================

CREATE TABLE analyses (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    ticker VARCHAR(20) NOT NULL,
    analysis_type VARCHAR(50) NOT NULL,  -- quick, comprehensive, deep_research

    -- Layer configuration
    layer_config JSONB NOT NULL DEFAULT '{}',  -- Which layers/agents were used
    layers_used TEXT[] DEFAULT ARRAY[]::TEXT[],  -- Array of layer names

    -- Status and timing
    status VARCHAR(20) NOT NULL DEFAULT 'in_progress',  -- in_progress, completed, failed
    started_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    completed_at TIMESTAMP WITH TIME ZONE,
    processing_time_seconds FLOAT,

    -- Request details
    request_data JSONB NOT NULL DEFAULT '{}',

    -- Final recommendation
    final_recommendation VARCHAR(20),  -- strong_buy, buy, hold, sell, strong_sell
    final_confidence FLOAT CHECK (final_confidence >= 0 AND final_confidence <= 1),

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    INDEX idx_analyses_ticker (ticker),
    INDEX idx_analyses_completed_at (completed_at),
    INDEX idx_analyses_status (status),
    INDEX idx_analyses_ticker_completed (ticker, completed_at DESC)
);

-- ============================================================================
-- Layer 1: Research & Analysis Results
-- ============================================================================

CREATE TABLE layer1_results (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    analysis_id UUID NOT NULL REFERENCES analyses(id) ON DELETE CASCADE,
    agent_type VARCHAR(50) NOT NULL,  -- fundamental_analyst, technical_analyst, etc.

    -- Agent output
    output JSONB NOT NULL DEFAULT '{}',  -- Full agent output
    confidence FLOAT CHECK (confidence >= 0 AND confidence <= 1),
    recommendation VARCHAR(20),  -- Agent's recommendation

    -- Key findings
    key_findings TEXT[] DEFAULT ARRAY[]::TEXT[],

    -- Data sources used
    data_sources JSONB DEFAULT '[]',

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    execution_time_seconds FLOAT,

    INDEX idx_layer1_analysis (analysis_id),
    INDEX idx_layer1_agent_type (agent_type),
    INDEX idx_layer1_analysis_agent (analysis_id, agent_type),
    UNIQUE (analysis_id, agent_type)
);

CREATE TABLE layer1_debates (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    analysis_id UUID NOT NULL REFERENCES analyses(id) ON DELETE CASCADE,
    debate_type VARCHAR(50) NOT NULL,  -- bull_bear, general

    -- Debate structure
    rounds JSONB NOT NULL DEFAULT '[]',  -- Array of debate rounds
    participants TEXT[] NOT NULL,

    -- Results
    bull_case JSONB,
    bear_case JSONB,
    consensus_view TEXT,
    key_disagreements TEXT[] DEFAULT ARRAY[]::TEXT[],
    risk_reward_ratio FLOAT,

    final_recommendation VARCHAR(20),
    confidence FLOAT CHECK (confidence >= 0 AND confidence <= 1),

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    INDEX idx_layer1_debates_analysis (analysis_id),
    UNIQUE (analysis_id, debate_type)
);

CREATE TABLE deep_research_reports (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    analysis_id UUID NOT NULL REFERENCES analyses(id) ON DELETE CASCADE,

    question TEXT NOT NULL,
    hypothesis TEXT,

    -- Investigation process
    investigation_steps JSONB NOT NULL DEFAULT '[]',  -- Array of ReACT steps
    iteration_count INT DEFAULT 0,

    -- Results
    findings TEXT[] DEFAULT ARRAY[]::TEXT[],
    conclusion TEXT,
    confidence FLOAT CHECK (confidence >= 0 AND confidence <= 1),

    -- Sources and limitations
    data_sources JSONB DEFAULT '[]',
    limitations TEXT[] DEFAULT ARRAY[]::TEXT[],

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    execution_time_seconds FLOAT,

    INDEX idx_deep_research_analysis (analysis_id),
    UNIQUE (analysis_id)
);

-- ============================================================================
-- Layer 2: Legendary Investor Analyses
-- ============================================================================

CREATE TABLE layer2_investor_analyses (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    analysis_id UUID NOT NULL REFERENCES analyses(id) ON DELETE CASCADE,

    investor_name VARCHAR(50) NOT NULL,  -- warren_buffett, peter_lynch, etc.
    agent_type VARCHAR(50) NOT NULL,

    -- Recommendation
    recommendation VARCHAR(20) NOT NULL,  -- strong_buy, buy, hold, sell, strong_sell
    confidence FLOAT NOT NULL CHECK (confidence >= 0 AND confidence <= 1),

    -- Analysis details
    reasoning TEXT NOT NULL,
    key_points TEXT[] DEFAULT ARRAY[]::TEXT[],

    -- Investor-specific metrics
    alignment_with_philosophy FLOAT CHECK (alignment_with_philosophy >= 0 AND alignment_with_philosophy <= 1),
    price_target FLOAT,
    position_size_recommendation FLOAT,
    time_horizon VARCHAR(50),

    -- Strengths and weaknesses identified
    strengths TEXT[] DEFAULT ARRAY[]::TEXT[],
    weaknesses TEXT[] DEFAULT ARRAY[]::TEXT[],
    deal_breakers TEXT[] DEFAULT ARRAY[]::TEXT[],

    -- Full output
    full_output JSONB DEFAULT '{}',

    -- Metadata
    layer1_data_used BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    execution_time_seconds FLOAT,

    INDEX idx_layer2_analysis (analysis_id),
    INDEX idx_layer2_investor (investor_name),
    INDEX idx_layer2_analysis_investor (analysis_id, investor_name),
    UNIQUE (analysis_id, investor_name)
);

CREATE TABLE layer2_debates (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    analysis_id UUID NOT NULL REFERENCES analyses(id) ON DELETE CASCADE,

    -- Participants
    participants TEXT[] NOT NULL,  -- Array of investor names

    -- Debate structure
    rounds JSONB NOT NULL DEFAULT '[]',  -- Array of debate rounds

    -- Results
    bullish_investors TEXT[] DEFAULT ARRAY[]::TEXT[],
    bearish_investors TEXT[] DEFAULT ARRAY[]::TEXT[],
    neutral_investors TEXT[] DEFAULT ARRAY[]::TEXT[],

    consensus_recommendation VARCHAR(20),
    consensus_confidence FLOAT CHECK (consensus_confidence >= 0 AND consensus_confidence <= 1),
    consensus_reasoning TEXT,

    dissenting_views JSONB DEFAULT '[]',
    key_disagreements TEXT[] DEFAULT ARRAY[]::TEXT[],

    -- Meta-analysis
    philosophy_breakdown JSONB DEFAULT '{}',  -- philosophy -> count
    avg_price_target FLOAT,
    price_target_range JSONB,  -- min, max, median

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    INDEX idx_layer2_debates_analysis (analysis_id),
    UNIQUE (analysis_id)
);

-- ============================================================================
-- Layer 3: Portfolio & Trading
-- ============================================================================

CREATE TABLE portfolios (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL,
    description TEXT,

    -- Portfolio details
    total_value FLOAT,
    cash_weight FLOAT DEFAULT 0.0,

    -- Metadata
    as_of_date DATE NOT NULL DEFAULT CURRENT_DATE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    INDEX idx_portfolios_name (name),
    INDEX idx_portfolios_as_of_date (as_of_date DESC)
);

CREATE TABLE portfolio_holdings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    portfolio_id UUID NOT NULL REFERENCES portfolios(id) ON DELETE CASCADE,

    -- Security identification
    ticker VARCHAR(20) NOT NULL,
    identifier_type VARCHAR(20) NOT NULL,  -- isin, ric, ticker, sedol, cusip
    identifier VARCHAR(50) NOT NULL,

    -- Position details
    shares INT,
    weight FLOAT CHECK (weight >= 0 AND weight <= 1),
    market_value FLOAT,
    cost_basis FLOAT,

    -- Optional metadata
    sector VARCHAR(100),
    country VARCHAR(100),
    acquisition_date TIMESTAMP WITH TIME ZONE,

    -- Snapshot date
    as_of_date DATE NOT NULL DEFAULT CURRENT_DATE,

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    INDEX idx_holdings_portfolio (portfolio_id),
    INDEX idx_holdings_ticker (ticker),
    INDEX idx_holdings_as_of_date (as_of_date DESC),
    INDEX idx_holdings_portfolio_date (portfolio_id, as_of_date DESC)
);

CREATE TABLE portfolio_decisions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    portfolio_id UUID NOT NULL REFERENCES portfolios(id) ON DELETE CASCADE,
    analysis_id UUID REFERENCES analyses(id) ON DELETE SET NULL,

    ticker VARCHAR(20) NOT NULL,

    -- Current state
    current_weight FLOAT,
    current_shares INT,

    -- Decision
    action VARCHAR(20) NOT NULL,  -- increase, decrease, hold, exit, add_new
    recommended_weight FLOAT,
    recommended_shares INT,

    -- Reasoning
    reasoning TEXT NOT NULL,
    key_factors TEXT[] DEFAULT ARRAY[]::TEXT[],

    -- Risk
    risk_score FLOAT CHECK (risk_score >= 0 AND risk_score <= 1),
    risk_factors TEXT[] DEFAULT ARRAY[]::TEXT[],

    -- Layer recommendations
    layer1_recommendation VARCHAR(20),
    layer2_consensus VARCHAR(20),

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    INDEX idx_portfolio_decisions_portfolio (portfolio_id),
    INDEX idx_portfolio_decisions_ticker (ticker),
    INDEX idx_portfolio_decisions_created (created_at DESC),
    INDEX idx_portfolio_decisions_portfolio_created (portfolio_id, created_at DESC)
);

CREATE TABLE rebalancing_plans (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    portfolio_id UUID NOT NULL REFERENCES portfolios(id) ON DELETE CASCADE,

    portfolio_name VARCHAR(100) NOT NULL,

    -- Current state
    current_total_value FLOAT NOT NULL,
    current_holdings JSONB NOT NULL DEFAULT '[]',

    -- Plan details
    decisions JSONB NOT NULL DEFAULT '[]',  -- Array of PortfolioDecision
    new_positions JSONB DEFAULT '[]',
    trades JSONB DEFAULT '[]',  -- Buy/Sell orders

    -- Expected outcomes
    expected_new_allocation JSONB DEFAULT '{}',  -- ticker -> weight
    expected_portfolio_metrics JSONB DEFAULT '{}',

    -- Reasoning
    rebalancing_rationale TEXT,
    key_changes TEXT[] DEFAULT ARRAY[]::TEXT[],

    -- Risk metrics
    current_sharpe FLOAT,
    expected_sharpe FLOAT,
    current_volatility FLOAT,
    expected_volatility FLOAT,

    -- Status
    status VARCHAR(20) DEFAULT 'proposed',  -- proposed, approved, executed, rejected

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    executed_at TIMESTAMP WITH TIME ZONE,

    INDEX idx_rebalancing_portfolio (portfolio_id),
    INDEX idx_rebalancing_status (status),
    INDEX idx_rebalancing_created (created_at DESC)
);

-- ============================================================================
-- Performance Tracking
-- ============================================================================

CREATE TABLE performance_tracking (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    -- Link to recommendation
    analysis_id UUID REFERENCES analyses(id) ON DELETE SET NULL,
    portfolio_decision_id UUID REFERENCES portfolio_decisions(id) ON DELETE SET NULL,

    ticker VARCHAR(20) NOT NULL,
    recommended_action VARCHAR(20) NOT NULL,
    recommended_price FLOAT,
    recommended_at TIMESTAMP WITH TIME ZONE NOT NULL,

    -- Actual performance
    actual_return_1d FLOAT,
    actual_return_1w FLOAT,
    actual_return_1m FLOAT,
    actual_return_3m FLOAT,
    actual_return_6m FLOAT,
    actual_return_1y FLOAT,

    -- Correctness
    was_correct BOOLEAN,
    directional_accuracy BOOLEAN,  -- Did it move in predicted direction?

    -- Attribution
    contributing_agent VARCHAR(50),
    contributing_layer VARCHAR(10),  -- layer1, layer2, layer3

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    last_updated TIMESTAMP WITH TIME ZONE,

    INDEX idx_performance_ticker (ticker),
    INDEX idx_performance_recommended_at (recommended_at DESC),
    INDEX idx_performance_was_correct (was_correct),
    INDEX idx_performance_agent (contributing_agent)
);

-- ============================================================================
-- Agent Performance Metrics
-- ============================================================================

CREATE TABLE agent_performance (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    agent_type VARCHAR(50) NOT NULL,
    agent_layer VARCHAR(10) NOT NULL,  -- layer1, layer2, layer3

    -- Period
    period_start DATE NOT NULL,
    period_end DATE NOT NULL,

    -- Performance metrics
    total_recommendations INT DEFAULT 0,
    correct_recommendations INT DEFAULT 0,
    accuracy_rate FLOAT,

    avg_confidence FLOAT,
    avg_return FLOAT,

    -- By recommendation type
    strong_buy_count INT DEFAULT 0,
    buy_count INT DEFAULT 0,
    hold_count INT DEFAULT 0,
    sell_count INT DEFAULT 0,
    strong_sell_count INT DEFAULT 0,

    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    INDEX idx_agent_perf_type (agent_type),
    INDEX idx_agent_perf_period (period_start, period_end),
    UNIQUE (agent_type, period_start, period_end)
);

-- ============================================================================
-- Triggers for updated_at timestamps
-- ============================================================================

CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_analyses_updated_at BEFORE UPDATE ON analyses
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_portfolios_updated_at BEFORE UPDATE ON portfolios
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_holdings_updated_at BEFORE UPDATE ON portfolio_holdings
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_agent_performance_updated_at BEFORE UPDATE ON agent_performance
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- ============================================================================
-- Views for Common Queries
-- ============================================================================

-- View: Recent analyses with full layer results
CREATE VIEW v_recent_analyses AS
SELECT
    a.id,
    a.ticker,
    a.analysis_type,
    a.status,
    a.layers_used,
    a.final_recommendation,
    a.final_confidence,
    a.completed_at,
    a.processing_time_seconds,
    COUNT(DISTINCT l1.id) as layer1_agent_count,
    COUNT(DISTINCT l2.id) as layer2_investor_count,
    json_agg(DISTINCT l2.investor_name) FILTER (WHERE l2.investor_name IS NOT NULL) as investors_consulted
FROM analyses a
LEFT JOIN layer1_results l1 ON a.id = l1.analysis_id
LEFT JOIN layer2_investor_analyses l2 ON a.id = l2.analysis_id
WHERE a.status = 'completed'
GROUP BY a.id
ORDER BY a.completed_at DESC;

-- View: Investor performance leaderboard
CREATE VIEW v_investor_leaderboard AS
SELECT
    investor_name,
    COUNT(*) as total_analyses,
    AVG(confidence) as avg_confidence,
    COUNT(*) FILTER (WHERE recommendation IN ('strong_buy', 'buy')) as bullish_count,
    COUNT(*) FILTER (WHERE recommendation IN ('strong_sell', 'sell')) as bearish_count,
    COUNT(*) FILTER (WHERE recommendation = 'hold') as neutral_count,
    AVG(alignment_with_philosophy) as avg_alignment
FROM layer2_investor_analyses
GROUP BY investor_name
ORDER BY total_analyses DESC;

-- ============================================================================
-- Comments
-- ============================================================================

COMMENT ON TABLE analyses IS 'Core analysis records for stock/portfolio evaluations';
COMMENT ON TABLE layer1_results IS 'Layer 1 (Research & Analysis) agent outputs';
COMMENT ON TABLE layer2_investor_analyses IS 'Layer 2 (Legendary Investors) individual analyses';
COMMENT ON TABLE layer2_debates IS 'Layer 2 investor council debates and consensus';
COMMENT ON TABLE portfolios IS 'Portfolio definitions';
COMMENT ON TABLE portfolio_holdings IS 'Individual holdings within portfolios';
COMMENT ON TABLE portfolio_decisions IS 'Layer 3 decisions for portfolio positions';
COMMENT ON TABLE rebalancing_plans IS 'Complete portfolio rebalancing plans';
COMMENT ON TABLE performance_tracking IS 'Track actual performance vs recommendations';
COMMENT ON TABLE agent_performance IS 'Aggregated performance metrics by agent';

-- ============================================================================
-- Initial Data / Seed Data
-- ============================================================================

-- (Optional: Insert default portfolio or configuration data here)

-- ============================================================================
-- Schema Version Tracking
-- ============================================================================

CREATE TABLE schema_versions (
    id SERIAL PRIMARY KEY,
    version VARCHAR(20) NOT NULL UNIQUE,
    description TEXT,
    applied_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

INSERT INTO schema_versions (version, description)
VALUES ('1.0.0', 'Initial schema with 3-layer architecture support');
