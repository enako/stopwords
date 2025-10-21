"""
市场数据源
集成 CoinGecko, CoinMarketCap 等市场数据 API
"""

import requests
from typing import Dict, List, Optional
from datetime import datetime, timedelta


class MarketDataSource:
    """加密货币市场数据源"""

    def __init__(self, coingecko_api_key: Optional[str] = None):
        """
        初始化市场数据源

        Args:
            coingecko_api_key: CoinGecko API 密钥（可选）
        """
        self.base_url = "https://api.coingecko.com/api/v3"
        self.api_key = coingecko_api_key
        self.session = requests.Session()
        if coingecko_api_key:
            self.session.headers.update({"x-cg-pro-api-key": coingecko_api_key})

    def get_market_overview(self) -> Dict:
        """
        获取市场整体概况

        Returns:
            市场总览数据
        """
        try:
            response = self.session.get(f"{self.base_url}/global")
            response.raise_for_status()
            data = response.json()

            market_data = data.get("data", {})
            return {
                "total_market_cap_usd": market_data.get("total_market_cap", {}).get("usd", 0),
                "total_volume_24h_usd": market_data.get("total_volume", {}).get("usd", 0),
                "btc_dominance": market_data.get("market_cap_percentage", {}).get("btc", 0),
                "eth_dominance": market_data.get("market_cap_percentage", {}).get("eth", 0),
                "active_cryptocurrencies": market_data.get("active_cryptocurrencies", 0),
                "markets": market_data.get("markets", 0),
                "market_cap_change_24h": market_data.get("market_cap_change_percentage_24h_usd", 0)
            }
        except Exception as e:
            return {"error": f"获取市场概况失败: {str(e)}"}

    def get_coin_price(self, coin_id: str, vs_currency: str = "usd") -> Dict:
        """
        获取特定加密货币价格

        Args:
            coin_id: 代币 ID（如 bitcoin, ethereum）
            vs_currency: 对比货币（默认 USD）

        Returns:
            价格数据
        """
        try:
            params = {
                "ids": coin_id,
                "vs_currencies": vs_currency,
                "include_market_cap": "true",
                "include_24hr_vol": "true",
                "include_24hr_change": "true",
                "include_last_updated_at": "true"
            }
            response = self.session.get(f"{self.base_url}/simple/price", params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": f"获取价格失败: {str(e)}"}

    def get_trending_coins(self) -> List[Dict]:
        """
        获取热门代币

        Returns:
            热门代币列表
        """
        try:
            response = self.session.get(f"{self.base_url}/search/trending")
            response.raise_for_status()
            data = response.json()

            trending = []
            for item in data.get("coins", [])[:10]:
                coin = item.get("item", {})
                trending.append({
                    "id": coin.get("id"),
                    "name": coin.get("name"),
                    "symbol": coin.get("symbol"),
                    "market_cap_rank": coin.get("market_cap_rank"),
                    "price_btc": coin.get("price_btc")
                })
            return trending
        except Exception as e:
            return [{"error": f"获取热门代币失败: {str(e)}"}]

    def get_coin_details(self, coin_id: str) -> Dict:
        """
        获取代币详细信息

        Args:
            coin_id: 代币 ID

        Returns:
            代币详细信息
        """
        try:
            params = {
                "localization": "false",
                "tickers": "false",
                "community_data": "true",
                "developer_data": "true"
            }
            response = self.session.get(f"{self.base_url}/coins/{coin_id}", params=params)
            response.raise_for_status()
            data = response.json()

            return {
                "id": data.get("id"),
                "name": data.get("name"),
                "symbol": data.get("symbol"),
                "description": data.get("description", {}).get("en", "")[:500],
                "market_cap_rank": data.get("market_cap_rank"),
                "current_price": data.get("market_data", {}).get("current_price", {}).get("usd"),
                "market_cap": data.get("market_data", {}).get("market_cap", {}).get("usd"),
                "total_volume": data.get("market_data", {}).get("total_volume", {}).get("usd"),
                "price_change_24h": data.get("market_data", {}).get("price_change_percentage_24h"),
                "price_change_7d": data.get("market_data", {}).get("price_change_percentage_7d"),
                "ath": data.get("market_data", {}).get("ath", {}).get("usd"),
                "atl": data.get("market_data", {}).get("atl", {}).get("usd"),
                "circulating_supply": data.get("market_data", {}).get("circulating_supply"),
                "total_supply": data.get("market_data", {}).get("total_supply"),
            }
        except Exception as e:
            return {"error": f"获取代币详情失败: {str(e)}"}

    def get_market_chart(self, coin_id: str, days: int = 7) -> Dict:
        """
        获取市场图表数据

        Args:
            coin_id: 代币 ID
            days: 历史天数

        Returns:
            价格历史数据
        """
        try:
            params = {
                "vs_currency": "usd",
                "days": str(days)
            }
            response = self.session.get(
                f"{self.base_url}/coins/{coin_id}/market_chart",
                params=params
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": f"获取图表数据失败: {str(e)}"}

    def get_top_gainers_losers(self, limit: int = 10) -> Dict:
        """
        获取涨跌幅排行

        Args:
            limit: 返回数量

        Returns:
            涨跌幅数据
        """
        try:
            params = {
                "vs_currency": "usd",
                "order": "market_cap_desc",
                "per_page": 100,
                "page": 1,
                "sparkline": "false",
                "price_change_percentage": "24h"
            }
            response = self.session.get(f"{self.base_url}/coins/markets", params=params)
            response.raise_for_status()
            coins = response.json()

            # 按24小时涨跌幅排序
            sorted_coins = sorted(
                coins,
                key=lambda x: x.get("price_change_percentage_24h", 0),
                reverse=True
            )

            gainers = sorted_coins[:limit]
            losers = sorted_coins[-limit:][::-1]

            return {
                "gainers": [
                    {
                        "name": coin["name"],
                        "symbol": coin["symbol"],
                        "current_price": coin["current_price"],
                        "price_change_24h": coin["price_change_percentage_24h"]
                    }
                    for coin in gainers
                ],
                "losers": [
                    {
                        "name": coin["name"],
                        "symbol": coin["symbol"],
                        "current_price": coin["current_price"],
                        "price_change_24h": coin["price_change_percentage_24h"]
                    }
                    for coin in losers
                ]
            }
        except Exception as e:
            return {"error": f"获取涨跌幅排行失败: {str(e)}"}
