"""
市场行情相关的 LangChain 工具
"""

from langchain.tools import Tool
from langchain.pydantic_v1 import BaseModel, Field
from typing import Optional, Type
import json

from ..data_sources.market_data import MarketDataSource


class CoinPriceInput(BaseModel):
    """获取代币价格的输入参数"""
    coin_id: str = Field(description="代币ID，如 bitcoin, ethereum, solana")
    vs_currency: str = Field(default="usd", description="对比货币，默认 USD")


class CoinDetailsInput(BaseModel):
    """获取代币详情的输入参数"""
    coin_id: str = Field(description="代币ID，如 bitcoin, ethereum, solana")


def create_market_tools(api_key: Optional[str] = None):
    """
    创建市场行情相关工具

    Args:
        api_key: CoinGecko API 密钥

    Returns:
        工具列表
    """
    market_source = MarketDataSource(coingecko_api_key=api_key)

    def get_market_overview(query: str = "") -> str:
        """获取加密货币市场整体概况"""
        result = market_source.get_market_overview()
        return json.dumps(result, ensure_ascii=False, indent=2)

    def get_coin_price(coin_id: str, vs_currency: str = "usd") -> str:
        """获取特定加密货币的当前价格"""
        result = market_source.get_coin_price(coin_id, vs_currency)
        return json.dumps(result, ensure_ascii=False, indent=2)

    def get_trending_coins(query: str = "") -> str:
        """获取当前热门的加密货币"""
        result = market_source.get_trending_coins()
        return json.dumps(result, ensure_ascii=False, indent=2)

    def get_coin_details(coin_id: str) -> str:
        """获取代币的详细信息，包括市值、价格变化、供应量等"""
        result = market_source.get_coin_details(coin_id)
        return json.dumps(result, ensure_ascii=False, indent=2)

    def get_top_gainers_losers(limit: str = "10") -> str:
        """获取涨跌幅排行榜"""
        try:
            limit_int = int(limit)
        except ValueError:
            limit_int = 10
        result = market_source.get_top_gainers_losers(limit_int)
        return json.dumps(result, ensure_ascii=False, indent=2)

    return [
        Tool(
            name="get_market_overview",
            func=get_market_overview,
            description="获取加密货币市场整体概况，包括总市值、24小时交易量、比特币和以太坊的市场占比等。当用户询问市场行情、整体趋势时使用。"
        ),
        Tool(
            name="get_coin_price",
            func=get_coin_price,
            description="获取特定加密货币的当前价格。输入格式：代币ID（如 bitcoin, ethereum, solana）。当用户询问某个代币的价格时使用。"
        ),
        Tool(
            name="get_trending_coins",
            func=get_trending_coins,
            description="获取当前最热门的加密货币列表。当用户询问热门代币、趋势币种时使用。"
        ),
        Tool(
            name="get_coin_details",
            func=get_coin_details,
            description="获取代币的详细信息，包括市值、价格变化、ATH/ATL、供应量等。输入：代币ID（如 bitcoin）。当用户需要深入了解某个代币时使用。"
        ),
        Tool(
            name="get_top_gainers_losers",
            func=get_top_gainers_losers,
            description="获取24小时涨跌幅排行榜，包括涨幅最大和跌幅最大的代币。输入：返回数量（默认10）。当用户询问涨跌榜时使用。"
        )
    ]


# 便捷函数
def get_market_overview_tool(api_key: Optional[str] = None) -> Tool:
    """获取市场概况工具"""
    return create_market_tools(api_key)[0]


def get_coin_price_tool(api_key: Optional[str] = None) -> Tool:
    """获取代币价格工具"""
    return create_market_tools(api_key)[1]


def get_trending_coins_tool(api_key: Optional[str] = None) -> Tool:
    """获取热门代币工具"""
    return create_market_tools(api_key)[2]


def get_coin_details_tool(api_key: Optional[str] = None) -> Tool:
    """获取代币详情工具"""
    return create_market_tools(api_key)[3]


def get_top_gainers_losers_tool(api_key: Optional[str] = None) -> Tool:
    """获取涨跌榜工具"""
    return create_market_tools(api_key)[4]
