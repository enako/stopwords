"""
自定义代理示例
演示如何创建和配置自定义的区块链智能助理
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blockchain_assistant.agents.blockchain_agent import BlockchainAgent
from blockchain_assistant.utils.config_loader import load_env_file

def main():
    """自定义代理示例"""
    # 加载环境变量
    load_env_file()

    # 获取 API 密钥
    api_keys = {
        "openai_api_key": os.getenv("OPENAI_API_KEY"),
        "coingecko_api_key": os.getenv("COINGECKO_API_KEY"),
        "cryptopanic_api_key": os.getenv("CRYPTOPANIC_API_KEY"),
        "etherscan_api_key": os.getenv("ETHERSCAN_API_KEY"),
        "bscscan_api_key": os.getenv("BSCSCAN_API_KEY"),
    }

    if not api_keys["openai_api_key"]:
        print("错误：请在 .env 文件中设置 OPENAI_API_KEY")
        return

    print("=" * 60)
    print("自定义代理配置示例")
    print("=" * 60 + "\n")

    # 显示配置的 API
    print("已配置的 API:")
    for key, value in api_keys.items():
        status = "✓" if value else "✗"
        print(f"  {status} {key}")

    # 创建自定义配置的代理
    print("\n正在创建智能助理...")
    agent = BlockchainAgent(
        openai_api_key=api_keys["openai_api_key"],
        model_name="gpt-3.5-turbo",  # 可以改为 gpt-4
        temperature=0.7,              # 调整创造性
        coingecko_api_key=api_keys.get("coingecko_api_key"),
        cryptopanic_api_key=api_keys.get("cryptopanic_api_key"),
        etherscan_api_key=api_keys.get("etherscan_api_key"),
        bscscan_api_key=api_keys.get("bscscan_api_key"),
        verbose=True                  # 显示详细日志
    )

    print("智能助理已创建！\n")

    # 测试查询
    test_query = "给我看看以太坊的详细信息"
    print(f"测试查询：{test_query}")
    print("-" * 60)
    response = agent.chat(test_query)
    print(response)

    print("\n" + "=" * 60)
    print("提示：您可以通过修改参数来自定义代理行为")
    print("=" * 60)

if __name__ == "__main__":
    main()
