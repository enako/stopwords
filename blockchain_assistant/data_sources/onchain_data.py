"""
链上数据源
集成区块链浏览器和链上分析 API
"""

import requests
from typing import Dict, List, Optional
from datetime import datetime


class OnchainDataSource:
    """链上数据源"""

    def __init__(
        self,
        etherscan_api_key: Optional[str] = None,
        bscscan_api_key: Optional[str] = None
    ):
        """
        初始化链上数据源

        Args:
            etherscan_api_key: Etherscan API 密钥
            bscscan_api_key: BSCScan API 密钥
        """
        self.etherscan_key = etherscan_api_key
        self.bscscan_key = bscscan_api_key
        self.etherscan_base = "https://api.etherscan.io/api"
        self.bscscan_base = "https://api.bscscan.com/api"
        self.session = requests.Session()

    def get_gas_price(self, chain: str = "ethereum") -> Dict:
        """
        获取 Gas 价格

        Args:
            chain: 区块链（ethereum 或 bsc）

        Returns:
            Gas 价格数据
        """
        try:
            if chain == "ethereum" and self.etherscan_key:
                params = {
                    "module": "gastracker",
                    "action": "gasoracle",
                    "apikey": self.etherscan_key
                }
                response = self.session.get(self.etherscan_base, params=params)
                response.raise_for_status()
                data = response.json()

                if data.get("status") == "1":
                    result = data.get("result", {})
                    return {
                        "chain": "Ethereum",
                        "safe_gas_price": result.get("SafeGasPrice"),
                        "propose_gas_price": result.get("ProposeGasPrice"),
                        "fast_gas_price": result.get("FastGasPrice"),
                        "unit": "Gwei"
                    }

            return {"error": "请配置 API 密钥或选择支持的链"}
        except Exception as e:
            return {"error": f"获取 Gas 价格失败: {str(e)}"}

    def get_wallet_balance(self, address: str, chain: str = "ethereum") -> Dict:
        """
        获取钱包余额

        Args:
            address: 钱包地址
            chain: 区块链

        Returns:
            余额数据
        """
        try:
            base_url = self.etherscan_base if chain == "ethereum" else self.bscscan_base
            api_key = self.etherscan_key if chain == "ethereum" else self.bscscan_key

            if not api_key:
                return {"error": "请配置 API 密钥"}

            params = {
                "module": "account",
                "action": "balance",
                "address": address,
                "tag": "latest",
                "apikey": api_key
            }

            response = self.session.get(base_url, params=params)
            response.raise_for_status()
            data = response.json()

            if data.get("status") == "1":
                balance_wei = int(data.get("result", 0))
                balance_eth = balance_wei / 10**18

                return {
                    "address": address,
                    "chain": chain,
                    "balance": balance_eth,
                    "unit": "ETH" if chain == "ethereum" else "BNB"
                }

            return {"error": "获取余额失败"}
        except Exception as e:
            return {"error": f"获取余额失败: {str(e)}"}

    def get_token_transfers(
        self,
        address: str,
        chain: str = "ethereum",
        limit: int = 10
    ) -> List[Dict]:
        """
        获取代币转账记录

        Args:
            address: 钱包地址
            chain: 区块链
            limit: 返回数量

        Returns:
            转账记录列表
        """
        try:
            base_url = self.etherscan_base if chain == "ethereum" else self.bscscan_base
            api_key = self.etherscan_key if chain == "ethereum" else self.bscscan_key

            if not api_key:
                return [{"error": "请配置 API 密钥"}]

            params = {
                "module": "account",
                "action": "tokentx",
                "address": address,
                "page": 1,
                "offset": limit,
                "sort": "desc",
                "apikey": api_key
            }

            response = self.session.get(base_url, params=params)
            response.raise_for_status()
            data = response.json()

            if data.get("status") == "1":
                transfers = []
                for tx in data.get("result", []):
                    transfers.append({
                        "hash": tx.get("hash"),
                        "from": tx.get("from"),
                        "to": tx.get("to"),
                        "value": int(tx.get("value", 0)) / 10**int(tx.get("tokenDecimal", 18)),
                        "token_name": tx.get("tokenName"),
                        "token_symbol": tx.get("tokenSymbol"),
                        "timestamp": datetime.fromtimestamp(int(tx.get("timeStamp", 0))).isoformat()
                    })
                return transfers

            return [{"error": "获取转账记录失败"}]
        except Exception as e:
            return [{"error": f"获取转账记录失败: {str(e)}"}]

    def analyze_smart_money(self, token_address: str, chain: str = "ethereum") -> Dict:
        """
        分析聪明钱行为（简化版）

        Args:
            token_address: 代币合约地址
            chain: 区块链

        Returns:
            聪明钱分析数据
        """
        try:
            # 这是一个简化的示例，实际实现需要更复杂的链上数据分析
            return {
                "token_address": token_address,
                "chain": chain,
                "analysis": "聪明钱分析需要订阅专业的链上数据服务",
                "recommendation": "可以集成 Nansen、Dune Analytics 等专业工具获取更详细的聪明钱数据",
                "features": [
                    "大额持仓者追踪",
                    "交易模式分析",
                    "资金流向监控",
                    "鲸鱼钱包识别"
                ]
            }
        except Exception as e:
            return {"error": f"分析失败: {str(e)}"}

    def get_top_holders(self, token_address: str, chain: str = "ethereum") -> List[Dict]:
        """
        获取代币持仓排行（需要专业 API）

        Args:
            token_address: 代币合约地址
            chain: 区块链

        Returns:
            持仓排行数据
        """
        return [{
            "info": "持仓排行需要订阅 Ethplorer、Moralis 等专业 API",
            "recommendation": "建议集成以下服务之一：",
            "services": [
                "Moralis API - 多链支持",
                "Ethplorer API - 以太坊专用",
                "Bitquery - GraphQL 接口",
                "Covalent API - 统一的区块链 API"
            ]
        }]
