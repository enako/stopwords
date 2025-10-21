"""
区块链智能助理主程序
"""

import os
import sys
from typing import Optional
import argparse

from .agents.blockchain_agent import create_blockchain_agent
from .utils.config_loader import load_config, get_env_var, load_env_file


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="区块链智能助理 - 基于 LangChain 的加密货币分析工具"
    )
    parser.add_argument(
        "--model",
        type=str,
        default="gpt-3.5-turbo",
        help="OpenAI 模型名称（默认：gpt-3.5-turbo）"
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.7,
        help="模型温度参数（默认：0.7）"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="显示详细日志"
    )
    parser.add_argument(
        "--config",
        type=str,
        help="配置文件路径"
    )

    args = parser.parse_args()

    # 加载 .env 文件
    load_env_file()

    # 获取 API 密钥
    openai_api_key = get_env_var("OPENAI_API_KEY")
    if not openai_api_key:
        print("错误：未设置 OPENAI_API_KEY 环境变量")
        print("请在 .env 文件中设置或通过环境变量提供")
        sys.exit(1)

    openai_base_url = get_env_var("OPENAI_API_BASE")
    coingecko_api_key = get_env_var("COINGECKO_API_KEY")
    cryptopanic_api_key = get_env_var("CRYPTOPANIC_API_KEY")
    etherscan_api_key = get_env_var("ETHERSCAN_API_KEY")
    bscscan_api_key = get_env_var("BSCSCAN_API_KEY")

    # 加载配置
    config = load_config(args.config)

    # 创建智能助理
    print("正在初始化区块链智能助理...")
    agent = create_blockchain_agent(
        openai_api_key=openai_api_key,
        openai_base_url=openai_base_url,
        model_name=args.model,
        temperature=args.temperature,
        coingecko_api_key=coingecko_api_key,
        cryptopanic_api_key=cryptopanic_api_key,
        etherscan_api_key=etherscan_api_key,
        bscscan_api_key=bscscan_api_key,
        verbose=args.verbose
    )

    print("\n" + "=" * 60)
    print("区块链智能助理已启动！")
    print("=" * 60)
    print("\n可以询问的问题类型：")
    print("  - 市场行情：'比特币现在多少钱？'")
    print("  - 热门代币：'现在哪些代币最火？'")
    print("  - 代币研究：'帮我分析一下以太坊'")
    print("  - 市场新闻：'有什么加密货币新闻？'")
    print("  - 交易策略：'给我一些交易建议'")
    print("  - Gas 价格：'以太坊 Gas 价格是多少？'")
    print("\n输入 'exit' 或 'quit' 退出\n")

    # 对话循环
    while True:
        try:
            user_input = input("\n您: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["exit", "quit", "退出"]:
                print("\n感谢使用区块链智能助理！再见！")
                break

            print("\n助理: ", end="", flush=True)
            response = agent.chat(user_input)
            print(response)

        except KeyboardInterrupt:
            print("\n\n收到中断信号，正在退出...")
            break
        except Exception as e:
            print(f"\n错误: {str(e)}")
            if args.verbose:
                import traceback
                traceback.print_exc()


if __name__ == "__main__":
    main()
