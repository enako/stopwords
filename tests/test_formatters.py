"""
格式化工具测试
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blockchain_assistant.utils.formatters import (
    format_price,
    format_percentage,
    format_market_cap,
    format_large_number
)


class TestFormatters(unittest.TestCase):
    """格式化工具测试类"""

    def test_format_price(self):
        """测试价格格式化"""
        self.assertEqual(format_price(1500000), "$1.50M")
        self.assertEqual(format_price(5000), "$5.00K")
        self.assertEqual(format_price(99.99), "$99.99")

    def test_format_percentage(self):
        """测试百分比格式化"""
        self.assertEqual(format_percentage(5.5), "+5.50%")
        self.assertEqual(format_percentage(-3.2), "-3.20%")
        self.assertEqual(format_percentage(0), "0.00%")

    def test_format_market_cap(self):
        """测试市值格式化"""
        self.assertEqual(format_market_cap(1_500_000_000_000), "$1.50T")
        self.assertEqual(format_market_cap(50_000_000_000), "$50.00B")
        self.assertEqual(format_market_cap(100_000_000), "$100.00M")

    def test_format_large_number(self):
        """测试大数字格式化"""
        self.assertEqual(format_large_number(1_000_000_000_000), "1.00T")
        self.assertEqual(format_large_number(5_000_000_000), "5.00B")
        self.assertEqual(format_large_number(1_500_000), "1.50M")
        self.assertEqual(format_large_number(3_500), "3.50K")


if __name__ == "__main__":
    unittest.main()
