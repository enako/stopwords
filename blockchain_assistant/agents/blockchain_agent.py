"""
区块链智能助理代理
"""

from typing import Optional, List, Dict, Any
from langchain.agents import AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from langchain_community.chat_models import ChatOpenAI
from langchain.tools import Tool

from ..tools.market_tools import create_market_tools
from ..tools.news_tools import create_news_tools
from ..tools.onchain_tools import create_onchain_tools
from ..tools.trading_tools import create_trading_tools


class BlockchainAgent:
    """区块链智能助理代理"""

    def __init__(
        self,
        openai_api_key: str,
        openai_base_url: Optional[str] = None,
        model_name: str = "gpt-3.5-turbo",
        temperature: float = 0.7,
        coingecko_api_key: Optional[str] = None,
        cryptopanic_api_key: Optional[str] = None,
        etherscan_api_key: Optional[str] = None,
        bscscan_api_key: Optional[str] = None,
        verbose: bool = True
    ):
        """
        初始化区块链智能助理

        Args:
            openai_api_key: OpenAI API 密钥
            openai_base_url: OpenAI API 基础URL（可选，用于代理或兼容API）
            model_name: 模型名称
            temperature: 温度参数
            coingecko_api_key: CoinGecko API 密钥
            cryptopanic_api_key: CryptoPanic API 密钥
            etherscan_api_key: Etherscan API 密钥
            bscscan_api_key: BSCScan API 密钥
            verbose: 是否显示详细日志
        """
        # 初始化 LLM
        llm_kwargs = {
            "openai_api_key": openai_api_key,
            "model_name": model_name,
            "temperature": temperature
        }
        if openai_base_url:
            llm_kwargs["openai_api_base"] = openai_base_url

        self.llm = ChatOpenAI(**llm_kwargs)

        # 初始化工具
        self.tools = self._create_tools(
            coingecko_api_key,
            cryptopanic_api_key,
            etherscan_api_key,
            bscscan_api_key
        )

        # 初始化记忆
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )

        # 创建代理
        self.agent = self._create_agent(verbose)

    def _create_tools(
        self,
        coingecko_key: Optional[str],
        cryptopanic_key: Optional[str],
        etherscan_key: Optional[str],
        bscscan_key: Optional[str]
    ) -> List[Tool]:
        """创建所有工具"""
        tools = []

        # 市场行情工具
        tools.extend(create_market_tools(coingecko_key))

        # 新闻工具
        tools.extend(create_news_tools(cryptopanic_key))

        # 链上数据工具
        tools.extend(create_onchain_tools(etherscan_key, bscscan_key))

        # 交易策略工具
        tools.extend(create_trading_tools())

        return tools

    def _create_agent(self, verbose: bool) -> AgentExecutor:
        """创建 ReAct 代理"""

        # 中文 ReAct 提示词模板
        template = """你是一个专业的区块链和加密货币智能助理。你可以帮助用户了解：
1. 加密货币市场行情和趋势分析
2. 加密货币新闻和市场情绪
3. 代币研究和基本面分析
4. 链上数据和聪明钱行为
5. 交易策略和风险管理

你有以下工具可以使用：

{tools}

工具名称列表：{tool_names}

请使用以下格式回答问题：

问题：你需要回答的输入问题
思考：你应该思考如何回答这个问题
行动：要采取的行动，必须是 [{tool_names}] 中的一个
行动输入：行动的输入
观察：行动的结果
...（这个思考/行动/行动输入/观察的循环可以重复多次）
思考：我现在知道最终答案了
最终答案：对原始输入问题的最终答案

重要提示：
- 回答时使用中文
- 提供专业、准确的信息
- 对于交易建议，务必提醒风险
- 如果数据不可用，说明原因并提供替代建议

开始！

问题：{input}
思考：{agent_scratchpad}
"""

        prompt = PromptTemplate(
            template=template,
            input_variables=["input", "agent_scratchpad"],
            partial_variables={
                "tools": "\n".join([f"{tool.name}: {tool.description}" for tool in self.tools]),
                "tool_names": ", ".join([tool.name for tool in self.tools])
            }
        )

        # 创建 ReAct 代理
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )

        # 创建执行器
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=verbose,
            handle_parsing_errors=True,
            max_iterations=5
        )

        return agent_executor

    def chat(self, message: str) -> str:
        """
        与助理对话

        Args:
            message: 用户消息

        Returns:
            助理回复
        """
        try:
            response = self.agent.invoke({"input": message})
            return response.get("output", "抱歉，我无法回答这个问题。")
        except Exception as e:
            return f"处理请求时出错: {str(e)}"

    def reset_memory(self):
        """重置对话记忆"""
        self.memory.clear()


def create_blockchain_agent(
    openai_api_key: str,
    openai_base_url: Optional[str] = None,
    model_name: str = "gpt-3.5-turbo",
    **kwargs
) -> BlockchainAgent:
    """
    便捷函数：创建区块链智能助理

    Args:
        openai_api_key: OpenAI API 密钥
        openai_base_url: OpenAI API 基础URL
        model_name: 模型名称
        **kwargs: 其他参数

    Returns:
        BlockchainAgent 实例
    """
    return BlockchainAgent(
        openai_api_key=openai_api_key,
        openai_base_url=openai_base_url,
        model_name=model_name,
        **kwargs
    )
