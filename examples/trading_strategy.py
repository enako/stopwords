"""
交易策略示例
演示如何使用交易策略工具
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blockchain_assistant.agents.blockchain_agent import create_blockchain_agent
from blockchain_assistant.utils.config_loader import load_env_file

def main():
    """交易策略示例"""
    # 加载环境变量
    load_env_file()

    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        print("错误：请在 .env 文件中设置 OPENAI_API_KEY")
        return

    print("=" * 60)
    print("交易策略示例")
    print("=" * 60 + "\n")

    # 创建智能助理
    agent = create_blockchain_agent(
        openai_api_key=openai_api_key,
        verbose=False
    )

    # 策略相关查询
    queries = [
        "给我一些加密货币交易的基本策略",
        "计算一下风险收益比：入场40000，目标45000，止损38000",
        "常用的技术指标有哪些？",
    ]

    for i, query in enumerate(queries, 1):
        print(f"\n{i}. {query}")
        print("-" * 60)
        response = agent.chat(query)
        print(response)
        print()

    # 风险提示
    print("\n" + "=" * 60)
    print("⚠️  风险提示")
    print("=" * 60)
    print("""
1. 以上策略仅供学习和研究使用
2. 加密货币市场波动极大，存在高风险
3. 请勿将全部资金投入单一资产
4. 务必设置止损，控制风险
5. 建议先进行模拟交易，积累经验
6. 任何投资决策请咨询专业财务顾问
    """)

if __name__ == "__main__":
    main()
