"""
简单查询示例
演示如何使用区块链智能助理进行基本查询
"""

import os
import sys

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blockchain_assistant.agents.blockchain_agent import create_blockchain_agent
from blockchain_assistant.utils.config_loader import load_env_file

def main():
    # 加载环境变量
    load_env_file()

    # 获取 API 密钥
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        print("错误：请在 .env 文件中设置 OPENAI_API_KEY")
        return

    # 创建智能助理
    print("正在初始化智能助理...")
    agent = create_blockchain_agent(
        openai_api_key=openai_api_key,
        model_name="gpt-3.5-turbo",
        verbose=False
    )

    # 示例查询列表
    queries = [
        "比特币现在多少钱？",
        "现在哪些代币最火？",
        "给我看看今天的涨幅榜",
    ]

    print("\n" + "=" * 60)
    print("简单查询示例")
    print("=" * 60 + "\n")

    for query in queries:
        print(f"\n问题：{query}")
        print("-" * 60)
        response = agent.chat(query)
        print(f"回答：{response}\n")

if __name__ == "__main__":
    main()
