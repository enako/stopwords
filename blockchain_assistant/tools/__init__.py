"""
LangChain 工具模块
将数据源功能封装为 LangChain 工具
"""

from .market_tools import (
    get_market_overview_tool,
    get_coin_price_tool,
    get_trending_coins_tool,
    get_coin_details_tool,
    get_top_gainers_losers_tool
)
from .news_tools import (
    get_latest_news_tool,
    get_sentiment_analysis_tool
)
from .onchain_tools import (
    get_gas_price_tool,
    analyze_smart_money_tool
)
from .trading_tools import (
    get_trading_strategy_tool,
    calculate_risk_reward_tool
)

__all__ = [
    "get_market_overview_tool",
    "get_coin_price_tool",
    "get_trending_coins_tool",
    "get_coin_details_tool",
    "get_top_gainers_losers_tool",
    "get_latest_news_tool",
    "get_sentiment_analysis_tool",
    "get_gas_price_tool",
    "analyze_smart_money_tool",
    "get_trading_strategy_tool",
    "calculate_risk_reward_tool"
]
