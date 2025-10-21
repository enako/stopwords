"""
市场分析示例
演示如何使用市场分析功能
"""

import os
import sys
import json

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blockchain_assistant.data_sources.market_data import MarketDataSource
from blockchain_assistant.utils.formatters import format_price, format_percentage, format_market_cap

def main():
    """市场分析示例"""
    print("=" * 60)
    print("市场分析示例")
    print("=" * 60 + "\n")

    # 创建市场数据源
    market = MarketDataSource()

    # 1. 获取市场概况
    print("1. 市场整体概况")
    print("-" * 60)
    overview = market.get_market_overview()
    if "error" not in overview:
        print(f"总市值: {format_market_cap(overview.get('total_market_cap_usd', 0))}")
        print(f"24小时总交易量: {format_market_cap(overview.get('total_volume_24h_usd', 0))}")
        print(f"BTC 市场占比: {overview.get('btc_dominance', 0):.2f}%")
        print(f"ETH 市场占比: {overview.get('eth_dominance', 0):.2f}%")
        print(f"活跃加密货币数量: {overview.get('active_cryptocurrencies', 0)}")
    else:
        print(f"获取失败: {overview['error']}")

    # 2. 获取比特币价格
    print("\n2. 比特币价格")
    print("-" * 60)
    btc_price = market.get_coin_price("bitcoin")
    if "error" not in btc_price:
        btc_data = btc_price.get("bitcoin", {})
        print(f"当前价格: ${btc_data.get('usd', 0):,.2f}")
        print(f"市值: {format_market_cap(btc_data.get('usd_market_cap', 0))}")
        print(f"24小时交易量: {format_market_cap(btc_data.get('usd_24h_vol', 0))}")
        print(f"24小时变化: {format_percentage(btc_data.get('usd_24h_change', 0))}")
    else:
        print(f"获取失败: {btc_price['error']}")

    # 3. 获取热门代币
    print("\n3. 热门代币 (Top 5)")
    print("-" * 60)
    trending = market.get_trending_coins()
    if trending and "error" not in trending[0]:
        for i, coin in enumerate(trending[:5], 1):
            print(f"{i}. {coin.get('name')} ({coin.get('symbol')})")
            print(f"   排名: #{coin.get('market_cap_rank', 'N/A')}")
    else:
        print(f"获取失败: {trending[0].get('error', '未知错误')}")

    # 4. 获取涨跌幅排行
    print("\n4. 涨幅榜 (Top 5)")
    print("-" * 60)
    gainers_losers = market.get_top_gainers_losers(5)
    if "error" not in gainers_losers:
        for i, coin in enumerate(gainers_losers.get("gainers", []), 1):
            print(f"{i}. {coin['name']} ({coin['symbol'].upper()})")
            print(f"   价格: ${coin['current_price']:,.4f}")
            print(f"   24h变化: {format_percentage(coin['price_change_24h'])}")
    else:
        print(f"获取失败: {gainers_losers['error']}")

    print("\n" + "=" * 60)
    print("注意：以上数据来自 CoinGecko API，仅供参考")
    print("=" * 60)

if __name__ == "__main__":
    main()
