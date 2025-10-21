"""
加密货币新闻相关的 LangChain 工具
"""

from langchain.tools import Tool
from langchain.pydantic_v1 import BaseModel, Field
from typing import Optional
import json

from ..data_sources.news_data import NewsDataSource


class NewsInput(BaseModel):
    """获取新闻的输入参数"""
    currencies: Optional[str] = Field(default=None, description="代币符号，如 BTC,ETH")
    filter_type: str = Field(default="rising", description="过滤类型：rising, hot, bullish, bearish")
    limit: int = Field(default=10, description="返回数量")


class SentimentInput(BaseModel):
    """情绪分析的输入参数"""
    currency: str = Field(default="BTC", description="代币符号，如 BTC, ETH")


def create_news_tools(api_key: Optional[str] = None):
    """
    创建新闻相关工具

    Args:
        api_key: CryptoPanic API 密钥

    Returns:
        工具列表
    """
    news_source = NewsDataSource(cryptopanic_api_key=api_key)

    def get_latest_news(query: str) -> str:
        """
        获取最新的加密货币新闻
        输入格式：代币符号（可选，如 BTC,ETH）或 "all" 获取所有新闻
        """
        currencies = None if query.lower() in ["all", ""] else query
        result = news_source.get_latest_news(currencies=currencies, limit=10)
        return json.dumps(result, ensure_ascii=False, indent=2)

    def get_sentiment_analysis(currency: str = "BTC") -> str:
        """
        获取特定代币的市场情绪分析
        输入：代币符号（如 BTC, ETH）
        """
        result = news_source.get_sentiment_analysis(currency)
        return json.dumps(result, ensure_ascii=False, indent=2)

    return [
        Tool(
            name="get_latest_news",
            func=get_latest_news,
            description="获取最新的加密货币新闻。输入代币符号（如 BTC）获取特定代币新闻，或输入 'all' 获取所有新闻。当用户询问新闻、资讯时使用。"
        ),
        Tool(
            name="get_sentiment_analysis",
            func=get_sentiment_analysis,
            description="分析特定代币的市场情绪（看涨/看跌/中性）。输入代币符号（如 BTC）。当用户询问市场情绪、社区看法时使用。"
        )
    ]


# 便捷函数
def get_latest_news_tool(api_key: Optional[str] = None) -> Tool:
    """获取最新新闻工具"""
    return create_news_tools(api_key)[0]


def get_sentiment_analysis_tool(api_key: Optional[str] = None) -> Tool:
    """获取情绪分析工具"""
    return create_news_tools(api_key)[1]
