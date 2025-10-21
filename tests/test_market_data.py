"""
市场数据源测试
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blockchain_assistant.data_sources.market_data import MarketDataSource


class TestMarketDataSource(unittest.TestCase):
    """市场数据源测试类"""

    def setUp(self):
        """测试前准备"""
        self.market = MarketDataSource()

    def test_get_market_overview(self):
        """测试获取市场概况"""
        result = self.market.get_market_overview()
        self.assertIsInstance(result, dict)

        if "error" not in result:
            self.assertIn("total_market_cap_usd", result)
            self.assertIn("btc_dominance", result)
            self.assertIsInstance(result["total_market_cap_usd"], (int, float))

    def test_get_coin_price(self):
        """测试获取代币价格"""
        result = self.market.get_coin_price("bitcoin")
        self.assertIsInstance(result, dict)

        if "error" not in result:
            self.assertIn("bitcoin", result)

    def test_get_trending_coins(self):
        """测试获取热门代币"""
        result = self.market.get_trending_coins()
        self.assertIsInstance(result, list)

        if result and "error" not in result[0]:
            self.assertGreater(len(result), 0)
            self.assertIn("name", result[0])
            self.assertIn("symbol", result[0])

    def test_get_coin_details(self):
        """测试获取代币详情"""
        result = self.market.get_coin_details("ethereum")
        self.assertIsInstance(result, dict)

        if "error" not in result:
            self.assertIn("name", result)
            self.assertIn("symbol", result)

    def test_get_top_gainers_losers(self):
        """测试获取涨跌榜"""
        result = self.market.get_top_gainers_losers(5)
        self.assertIsInstance(result, dict)

        if "error" not in result:
            self.assertIn("gainers", result)
            self.assertIn("losers", result)


if __name__ == "__main__":
    unittest.main()
