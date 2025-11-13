"""
Configuration management for AI Trading System.
"""

import os
from functools import lru_cache
from pathlib import Path
from typing import List, Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # =============================================================================
    # Application Settings
    # =============================================================================
    environment: str = Field(default="development", alias="ENVIRONMENT")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    debug: bool = Field(default=False, alias="DEBUG")

    # =============================================================================
    # LLM Provider API Keys
    # =============================================================================
    openai_api_key: Optional[str] = Field(default=None, alias="OPENAI_API_KEY")
    anthropic_api_key: Optional[str] = Field(default=None, alias="ANTHROPIC_API_KEY")
    openrouter_api_key: Optional[str] = Field(default=None, alias="OPENROUTER_API_KEY")

    # =============================================================================
    # Premium Data Sources
    # =============================================================================
    refinitiv_app_key: Optional[str] = Field(default=None, alias="REFINITIV_APP_KEY")
    refinitiv_username: Optional[str] = Field(default=None, alias="REFINITIV_USERNAME")
    refinitiv_password: Optional[str] = Field(default=None, alias="REFINITIV_PASSWORD")

    datastream_username: Optional[str] = Field(default=None, alias="DATASTREAM_USERNAME")
    datastream_password: Optional[str] = Field(default=None, alias="DATASTREAM_PASSWORD")

    bloomberg_api_key: Optional[str] = Field(default=None, alias="BLOOMBERG_API_KEY")

    # =============================================================================
    # Open Source Data Sources
    # =============================================================================
    alpha_vantage_api_key: Optional[str] = Field(default=None, alias="ALPHA_VANTAGE_API_KEY")
    fmp_api_key: Optional[str] = Field(default=None, alias="FMP_API_KEY")
    polygon_api_key: Optional[str] = Field(default=None, alias="POLYGON_API_KEY")

    # =============================================================================
    # News & Sentiment
    # =============================================================================
    newsapi_key: Optional[str] = Field(default=None, alias="NEWSAPI_KEY")

    twitter_api_key: Optional[str] = Field(default=None, alias="TWITTER_API_KEY")
    twitter_api_secret: Optional[str] = Field(default=None, alias="TWITTER_API_SECRET")
    twitter_bearer_token: Optional[str] = Field(default=None, alias="TWITTER_BEARER_TOKEN")
    twitter_access_token: Optional[str] = Field(default=None, alias="TWITTER_ACCESS_TOKEN")
    twitter_access_token_secret: Optional[str] = Field(
        default=None, alias="TWITTER_ACCESS_TOKEN_SECRET"
    )

    reddit_client_id: Optional[str] = Field(default=None, alias="REDDIT_CLIENT_ID")
    reddit_client_secret: Optional[str] = Field(default=None, alias="REDDIT_CLIENT_SECRET")
    reddit_user_agent: str = Field(
        default="ai-trading-system/0.1.0", alias="REDDIT_USER_AGENT"
    )

    stocktwits_api_key: Optional[str] = Field(default=None, alias="STOCKTWITS_API_KEY")

    # =============================================================================
    # Search & Web Data
    # =============================================================================
    serper_api_key: Optional[str] = Field(default=None, alias="SERPER_API_KEY")
    serpapi_key: Optional[str] = Field(default=None, alias="SERPAPI_KEY")
    tavily_api_key: Optional[str] = Field(default=None, alias="TAVILY_API_KEY")

    # =============================================================================
    # Database Configuration
    # =============================================================================
    postgres_host: str = Field(default="localhost", alias="POSTGRES_HOST")
    postgres_port: int = Field(default=5432, alias="POSTGRES_PORT")
    postgres_db: str = Field(default="ai_trading_db", alias="POSTGRES_DB")
    postgres_user: str = Field(default="trading_user", alias="POSTGRES_USER")
    postgres_password: str = Field(default="password", alias="POSTGRES_PASSWORD")

    mongodb_uri: str = Field(default="mongodb://localhost:27017/", alias="MONGODB_URI")
    mongodb_db: str = Field(default="ai_trading_db", alias="MONGODB_DB")

    redis_host: str = Field(default="localhost", alias="REDIS_HOST")
    redis_port: int = Field(default=6379, alias="REDIS_PORT")
    redis_password: Optional[str] = Field(default=None, alias="REDIS_PASSWORD")
    redis_db: int = Field(default=0, alias="REDIS_DB")

    # =============================================================================
    # LangChain/LangSmith
    # =============================================================================
    langchain_tracing_v2: bool = Field(default=False, alias="LANGCHAIN_TRACING_V2")
    langchain_endpoint: str = Field(
        default="https://api.smith.langchain.com", alias="LANGCHAIN_ENDPOINT"
    )
    langchain_api_key: Optional[str] = Field(default=None, alias="LANGCHAIN_API_KEY")
    langchain_project: str = Field(default="ai-trading-system", alias="LANGCHAIN_PROJECT")

    # =============================================================================
    # Agent Configuration
    # =============================================================================
    default_fast_model: str = Field(default="gpt-4o-mini", alias="DEFAULT_FAST_MODEL")
    deep_research_model: str = Field(default="o1-preview", alias="DEEP_RESEARCH_MODEL")
    standard_model: str = Field(default="gpt-4o", alias="STANDARD_MODEL")

    max_react_iterations: int = Field(default=10, alias="MAX_REACT_ITERATIONS")
    debate_rounds: int = Field(default=3, alias="DEBATE_ROUNDS")

    # =============================================================================
    # Risk & Portfolio Settings
    # =============================================================================
    max_position_size: float = Field(default=0.10, alias="MAX_POSITION_SIZE")
    max_portfolio_volatility: float = Field(default=0.20, alias="MAX_PORTFOLIO_VOLATILITY")
    risk_free_rate: float = Field(default=0.045, alias="RISK_FREE_RATE")

    # =============================================================================
    # Performance & Caching
    # =============================================================================
    enable_cache: bool = Field(default=True, alias="ENABLE_CACHE")
    cache_ttl: int = Field(default=3600, alias="CACHE_TTL")
    max_concurrent_agents: int = Field(default=5, alias="MAX_CONCURRENT_AGENTS")
    request_timeout: int = Field(default=30, alias="REQUEST_TIMEOUT")

    # =============================================================================
    # Security
    # =============================================================================
    secret_key: str = Field(
        default="change-this-secret-key-in-production", alias="SECRET_KEY"
    )
    rate_limit_per_minute: int = Field(default=60, alias="RATE_LIMIT_PER_MINUTE")

    # =============================================================================
    # MCP Server
    # =============================================================================
    mcp_server_host: str = Field(default="localhost", alias="MCP_SERVER_HOST")
    mcp_server_port: int = Field(default=8000, alias="MCP_SERVER_PORT")
    enable_mcp_server: bool = Field(default=False, alias="ENABLE_MCP_SERVER")

    # =============================================================================
    # Notifications
    # =============================================================================
    smtp_host: Optional[str] = Field(default=None, alias="SMTP_HOST")
    smtp_port: int = Field(default=587, alias="SMTP_PORT")
    smtp_username: Optional[str] = Field(default=None, alias="SMTP_USERNAME")
    smtp_password: Optional[str] = Field(default=None, alias="SMTP_PASSWORD")
    alert_email_to: Optional[str] = Field(default=None, alias="ALERT_EMAIL_TO")

    slack_webhook_url: Optional[str] = Field(default=None, alias="SLACK_WEBHOOK_URL")

    # =============================================================================
    # Feature Flags
    # =============================================================================
    enable_experimental: bool = Field(default=False, alias="ENABLE_EXPERIMENTAL")
    enable_live_trading: bool = Field(default=False, alias="ENABLE_LIVE_TRADING")
    enable_paper_trading: bool = Field(default=True, alias="ENABLE_PAPER_TRADING")

    data_source_priority: str = Field(
        default="openbb,yfinance,alpha_vantage", alias="DATA_SOURCE_PRIORITY"
    )

    # Development
    hot_reload: bool = Field(default=True, alias="HOT_RELOAD")
    enable_profiling: bool = Field(default=False, alias="ENABLE_PROFILING")

    # =============================================================================
    # Computed Properties
    # =============================================================================

    @property
    def postgres_url(self) -> str:
        """Get PostgreSQL connection URL."""
        return (
            f"postgresql://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def redis_url(self) -> str:
        """Get Redis connection URL."""
        if self.redis_password:
            return f"redis://:{self.redis_password}@{self.redis_host}:{self.redis_port}/{self.redis_db}"
        return f"redis://{self.redis_host}:{self.redis_port}/{self.redis_db}"

    @property
    def data_sources_priority_list(self) -> List[str]:
        """Get data source priority as list."""
        return [s.strip() for s in self.data_source_priority.split(",")]

    @property
    def has_premium_data_sources(self) -> bool:
        """Check if premium data sources are configured."""
        return bool(
            self.refinitiv_app_key or self.bloomberg_api_key or self.datastream_username
        )

    @property
    def has_social_sentiment_sources(self) -> bool:
        """Check if social sentiment sources are configured."""
        return bool(
            self.twitter_bearer_token or self.reddit_client_id or self.stocktwits_api_key
        )

    def validate_required_keys(self) -> None:
        """Validate that required API keys are present."""
        if not self.openai_api_key and not self.anthropic_api_key:
            raise ValueError(
                "At least one LLM provider API key is required "
                "(OPENAI_API_KEY or ANTHROPIC_API_KEY)"
            )

        if self.enable_live_trading and not self.has_premium_data_sources:
            raise ValueError(
                "Premium data sources required for live trading. "
                "Set ENABLE_LIVE_TRADING=false or configure Refinitiv/Bloomberg."
            )


@lru_cache
def get_settings() -> Settings:
    """
    Get cached settings instance.

    Returns:
        Settings: Application settings
    """
    settings = Settings()

    # Validate required keys on first load
    try:
        settings.validate_required_keys()
    except ValueError as e:
        # In development, just warn
        if settings.environment == "development":
            print(f"WARNING: {e}")
        else:
            raise

    return settings


# Convenience function to get project root
def get_project_root() -> Path:
    """Get project root directory."""
    return Path(__file__).parent.parent


# Export commonly used settings
settings = get_settings()
