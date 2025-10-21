"""
LangChain 链模块
实现各种专用的对话链
"""

from .market_analysis_chain import create_market_analysis_chain
from .news_summary_chain import create_news_summary_chain

__all__ = [
    "create_market_analysis_chain",
    "create_news_summary_chain"
]
