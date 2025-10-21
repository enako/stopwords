"""
新闻摘要链
"""

from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.chat_models import ChatOpenAI
from typing import Optional


def create_news_summary_chain(
    openai_api_key: str,
    openai_base_url: Optional[str] = None,
    model_name: str = "gpt-3.5-turbo"
):
    """
    创建新闻摘要链

    Args:
        openai_api_key: OpenAI API 密钥
        openai_base_url: OpenAI API 基础URL
        model_name: 模型名称

    Returns:
        LLMChain 实例
    """

    # 新闻摘要提示词模板
    template = """你是一个专业的加密货币新闻分析师。请分析以下新闻内容，提供简洁的摘要和关键要点。

新闻内容：
{news_content}

请提供：
1. 核心摘要（2-3句话）
2. 关键要点（3-5个要点）
3. 对市场的潜在影响
4. 相关的加密货币或项目

新闻分析：
"""

    prompt = PromptTemplate(
        input_variables=["news_content"],
        template=template
    )

    llm_kwargs = {
        "openai_api_key": openai_api_key,
        "model_name": model_name,
        "temperature": 0.5
    }
    if openai_base_url:
        llm_kwargs["openai_api_base"] = openai_base_url

    llm = ChatOpenAI(**llm_kwargs)

    chain = LLMChain(llm=llm, prompt=prompt)

    return chain
