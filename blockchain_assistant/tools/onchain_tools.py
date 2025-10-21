"""
链上数据分析相关的 LangChain 工具
"""

from langchain.tools import Tool
from langchain.pydantic_v1 import BaseModel, Field
from typing import Optional
import json

from ..data_sources.onchain_data import OnchainDataSource


class GasPriceInput(BaseModel):
    """Gas价格输入参数"""
    chain: str = Field(default="ethereum", description="区块链名称：ethereum 或 bsc")


class SmartMoneyInput(BaseModel):
    """聪明钱分析输入参数"""
    token_address: str = Field(description="代币合约地址")
    chain: str = Field(default="ethereum", description="区块链名称")


def create_onchain_tools(
    etherscan_key: Optional[str] = None,
    bscscan_key: Optional[str] = None
):
    """
    创建链上数据分析工具

    Args:
        etherscan_key: Etherscan API 密钥
        bscscan_key: BSCScan API 密钥

    Returns:
        工具列表
    """
    onchain_source = OnchainDataSource(
        etherscan_api_key=etherscan_key,
        bscscan_api_key=bscscan_key
    )

    def get_gas_price(chain: str = "ethereum") -> str:
        """
        获取当前 Gas 价格
        输入：区块链名称（ethereum 或 bsc）
        """
        result = onchain_source.get_gas_price(chain)
        return json.dumps(result, ensure_ascii=False, indent=2)

    def analyze_smart_money(query: str) -> str:
        """
        分析聪明钱行为
        输入格式：代币合约地址
        """
        result = onchain_source.analyze_smart_money(query)
        return json.dumps(result, ensure_ascii=False, indent=2)

    def get_wallet_balance(query: str) -> str:
        """
        查询钱包余额
        输入：钱包地址
        """
        result = onchain_source.get_wallet_balance(query)
        return json.dumps(result, ensure_ascii=False, indent=2)

    return [
        Tool(
            name="get_gas_price",
            func=get_gas_price,
            description="获取以太坊或 BSC 的当前 Gas 价格。输入：区块链名称（ethereum 或 bsc）。当用户询问交易费用、Gas 价格时使用。"
        ),
        Tool(
            name="analyze_smart_money",
            func=analyze_smart_money,
            description="分析聪明钱（大户、机构）对某个代币的操作行为。输入：代币合约地址。当用户询问聪明钱、巨鲸行为、机构动向时使用。"
        ),
        Tool(
            name="get_wallet_balance",
            func=get_wallet_balance,
            description="查询以太坊钱包的余额。输入：钱包地址。当用户需要查询钱包余额时使用。"
        )
    ]


# 便捷函数
def get_gas_price_tool(
    etherscan_key: Optional[str] = None,
    bscscan_key: Optional[str] = None
) -> Tool:
    """获取 Gas 价格工具"""
    return create_onchain_tools(etherscan_key, bscscan_key)[0]


def analyze_smart_money_tool(
    etherscan_key: Optional[str] = None,
    bscscan_key: Optional[str] = None
) -> Tool:
    """聪明钱分析工具"""
    return create_onchain_tools(etherscan_key, bscscan_key)[1]
