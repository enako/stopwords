"""
数据源集成模块
整合各类区块链和加密货币数据源
"""

from .market_data import MarketDataSource
from .news_data import NewsDataSource
from .onchain_data import OnchainDataSource

__all__ = ["MarketDataSource", "NewsDataSource", "OnchainDataSource"]
