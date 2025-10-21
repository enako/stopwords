"""
工具测试
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blockchain_assistant.tools.market_tools import create_market_tools
from blockchain_assistant.tools.trading_tools import create_trading_tools


class TestTools(unittest.TestCase):
    """工具测试类"""

    def test_create_market_tools(self):
        """测试创建市场工具"""
        tools = create_market_tools()
        self.assertIsInstance(tools, list)
        self.assertGreater(len(tools), 0)

        # 检查工具名称
        tool_names = [tool.name for tool in tools]
        self.assertIn("get_market_overview", tool_names)
        self.assertIn("get_coin_price", tool_names)

    def test_create_trading_tools(self):
        """测试创建交易工具"""
        tools = create_trading_tools()
        self.assertIsInstance(tools, list)
        self.assertGreater(len(tools), 0)

        tool_names = [tool.name for tool in tools]
        self.assertIn("get_trading_strategy", tool_names)
        self.assertIn("calculate_risk_reward", tool_names)

    def test_market_overview_tool(self):
        """测试市场概况工具"""
        tools = create_market_tools()
        market_overview_tool = tools[0]

        result = market_overview_tool.func("")
        self.assertIsInstance(result, str)

    def test_risk_reward_calculation(self):
        """测试风险收益比计算"""
        tools = create_trading_tools()
        risk_reward_tool = None

        for tool in tools:
            if tool.name == "calculate_risk_reward":
                risk_reward_tool = tool
                break

        self.assertIsNotNone(risk_reward_tool)

        # 测试正确格式
        result = risk_reward_tool.func("100,120,95")
        self.assertIsInstance(result, str)
        self.assertIn("风险收益比", result)


if __name__ == "__main__":
    unittest.main()
