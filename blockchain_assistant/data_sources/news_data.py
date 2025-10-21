"""
新闻数据源
集成加密货币新闻 API
"""

import requests
from typing import Dict, List, Optional
from datetime import datetime, timedelta


class NewsDataSource:
    """加密货币新闻数据源"""

    def __init__(self, cryptopanic_api_key: Optional[str] = None):
        """
        初始化新闻数据源

        Args:
            cryptopanic_api_key: CryptoPanic API 密钥（可选）
        """
        self.cryptopanic_base = "https://cryptopanic.com/api/v1"
        self.api_key = cryptopanic_api_key
        self.session = requests.Session()

    def get_latest_news(
        self,
        currencies: Optional[str] = None,
        filter_type: str = "rising",
        limit: int = 10
    ) -> List[Dict]:
        """
        获取最新加密货币新闻

        Args:
            currencies: 代币符号（如 BTC,ETH）
            filter_type: 过滤类型（rising, hot, bullish, bearish）
            limit: 返回数量

        Returns:
            新闻列表
        """
        try:
            params = {
                "auth_token": self.api_key,
                "filter": filter_type
            }
            if currencies:
                params["currencies"] = currencies

            response = self.session.get(f"{self.cryptopanic_base}/posts/", params=params)
            response.raise_for_status()
            data = response.json()

            news_list = []
            for post in data.get("results", [])[:limit]:
                news_list.append({
                    "title": post.get("title"),
                    "url": post.get("url"),
                    "published_at": post.get("published_at"),
                    "source": post.get("source", {}).get("title"),
                    "votes": {
                        "positive": post.get("votes", {}).get("positive", 0),
                        "negative": post.get("votes", {}).get("negative", 0),
                        "important": post.get("votes", {}).get("important", 0)
                    },
                    "currencies": [c.get("code") for c in post.get("currencies", [])]
                })

            return news_list
        except Exception as e:
            return [{"error": f"获取新闻失败: {str(e)}"}]

    def search_news(self, query: str, limit: int = 10) -> List[Dict]:
        """
        搜索加密货币新闻

        Args:
            query: 搜索关键词
            limit: 返回数量

        Returns:
            新闻列表
        """
        # 使用免费的 RSS 源作为备选方案
        try:
            # 这里可以集成更多新闻源
            # 示例：使用 CoinDesk RSS
            return self._get_coindesk_news(query, limit)
        except Exception as e:
            return [{"error": f"搜索新闻失败: {str(e)}"}]

    def _get_coindesk_news(self, query: str, limit: int) -> List[Dict]:
        """
        从 CoinDesk 获取新闻（备选方案）

        Args:
            query: 搜索关键词
            limit: 返回数量

        Returns:
            新闻列表
        """
        # 这是一个简化的实现，实际应该使用 RSS 解析器
        news_list = [
            {
                "title": f"关于 {query} 的加密货币新闻",
                "description": "请配置 CryptoPanic API 密钥以获取实时新闻",
                "source": "系统提示",
                "published_at": datetime.now().isoformat()
            }
        ]
        return news_list

    def get_sentiment_analysis(self, currency: str = "BTC") -> Dict:
        """
        获取市场情绪分析

        Args:
            currency: 代币符号

        Returns:
            情绪分析数据
        """
        try:
            # 基于新闻投票进行简单情绪分析
            news = self.get_latest_news(currencies=currency, limit=50)

            if not news or "error" in news[0]:
                return {"error": "无法获取情绪数据"}

            total_positive = sum(n.get("votes", {}).get("positive", 0) for n in news)
            total_negative = sum(n.get("votes", {}).get("negative", 0) for n in news)
            total_important = sum(n.get("votes", {}).get("important", 0) for n in news)

            total_votes = total_positive + total_negative
            sentiment_score = (total_positive - total_negative) / max(total_votes, 1)

            return {
                "currency": currency,
                "sentiment_score": sentiment_score,
                "sentiment": "看涨" if sentiment_score > 0.1 else "看跌" if sentiment_score < -0.1 else "中性",
                "positive_votes": total_positive,
                "negative_votes": total_negative,
                "important_news": total_important,
                "total_news": len(news)
            }
        except Exception as e:
            return {"error": f"获取情绪分析失败: {str(e)}"}
