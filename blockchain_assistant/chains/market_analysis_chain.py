"""
市场分析链
"""

from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.chat_models import ChatOpenAI
from typing import Optional


def create_market_analysis_chain(
    openai_api_key: str,
    openai_base_url: Optional[str] = None,
    model_name: str = "gpt-3.5-turbo"
):
    """
    创建市场分析链

    Args:
        openai_api_key: OpenAI API 密钥
        openai_base_url: OpenAI API 基础URL
        model_name: 模型名称

    Returns:
        LLMChain 实例
    """

    # 市场分析提示词模板
    template = """你是一个专业的加密货币市场分析师。基于以下市场数据，提供深入的分析和见解。

市场数据：
{market_data}

请从以下角度进行分析：
1. 市场整体趋势（牛市/熊市/震荡）
2. 主要加密货币表现
3. 市场情绪和投资者行为
4. 潜在的风险和机会
5. 短期和中期展望

分析报告：
"""

    prompt = PromptTemplate(
        input_variables=["market_data"],
        template=template
    )

    llm_kwargs = {
        "openai_api_key": openai_api_key,
        "model_name": model_name,
        "temperature": 0.7
    }
    if openai_base_url:
        llm_kwargs["openai_api_base"] = openai_base_url

    llm = ChatOpenAI(**llm_kwargs)

    chain = LLMChain(llm=llm, prompt=prompt)

    return chain
