"""
交易策略相关的 LangChain 工具
"""

from langchain.tools import Tool
from langchain.pydantic_v1 import BaseModel, Field
from typing import Optional
import json


class TradingStrategyInput(BaseModel):
    """交易策略输入参数"""
    coin_id: str = Field(description="代币ID")
    strategy_type: str = Field(default="swing", description="策略类型：day_trade, swing, long_term")


class RiskRewardInput(BaseModel):
    """风险收益计算输入参数"""
    entry_price: float = Field(description="入场价格")
    target_price: float = Field(description="目标价格")
    stop_loss: float = Field(description="止损价格")


def create_trading_tools():
    """
    创建交易策略工具

    Returns:
        工具列表
    """

    def get_trading_strategy(query: str) -> str:
        """
        提供基本的交易策略建议
        输入格式：代币ID（如 bitcoin）
        """
        strategies = {
            "basic_strategy": {
                "策略类型": "趋势跟踪策略",
                "建议": [
                    "1. 技术分析：关注移动平均线（MA50, MA200）的金叉和死叉",
                    "2. 支撑位和阻力位：识别关键价格水平",
                    "3. 成交量确认：价格突破需要成交量配合",
                    "4. 风险管理：单笔交易风险不超过总资金的 2-3%",
                    "5. 止损设置：在支撑位下方 3-5% 设置止损"
                ],
                "技术指标": {
                    "RSI": "相对强弱指数，超买>70，超卖<30",
                    "MACD": "趋势指标，关注柱状图和信号线交叉",
                    "布林带": "波动率指标，价格触及上下轨时注意反转"
                },
                "注意事项": [
                    "加密货币市场波动大，需要严格止损",
                    "避免追涨杀跌，等待合适的入场时机",
                    "分批建仓和分批获利，降低风险",
                    "关注宏观市场情绪和监管政策"
                ]
            }
        }

        result = {
            "coin": query if query else "通用",
            "strategies": strategies,
            "disclaimer": "以上仅为教育目的的策略框架，不构成投资建议。请根据自身情况谨慎决策。"
        }

        return json.dumps(result, ensure_ascii=False, indent=2)

    def calculate_risk_reward(query: str) -> str:
        """
        计算风险收益比
        输入格式：入场价格,目标价格,止损价格（用逗号分隔，如 "100,120,95"）
        """
        try:
            parts = query.split(",")
            if len(parts) != 3:
                return json.dumps({
                    "error": "输入格式错误",
                    "format": "入场价格,目标价格,止损价格（如 100,120,95）"
                }, ensure_ascii=False)

            entry = float(parts[0].strip())
            target = float(parts[1].strip())
            stop_loss = float(parts[2].strip())

            # 计算收益和风险
            potential_profit = target - entry
            potential_loss = entry - stop_loss

            if potential_loss <= 0:
                return json.dumps({
                    "error": "止损价格必须低于入场价格"
                }, ensure_ascii=False)

            risk_reward_ratio = potential_profit / potential_loss

            result = {
                "入场价格": entry,
                "目标价格": target,
                "止损价格": stop_loss,
                "潜在收益": f"{potential_profit:.2f} ({(potential_profit/entry*100):.2f}%)",
                "潜在损失": f"{potential_loss:.2f} ({(potential_loss/entry*100):.2f}%)",
                "风险收益比": f"{risk_reward_ratio:.2f}:1",
                "评估": _evaluate_risk_reward(risk_reward_ratio)
            }

            return json.dumps(result, ensure_ascii=False, indent=2)

        except ValueError:
            return json.dumps({
                "error": "价格必须为数字",
                "example": "100,120,95"
            }, ensure_ascii=False)

    def _evaluate_risk_reward(ratio: float) -> str:
        """评估风险收益比"""
        if ratio >= 3:
            return "优秀 - 风险收益比很好，符合交易标准"
        elif ratio >= 2:
            return "良好 - 风险收益比合理，可以考虑"
        elif ratio >= 1:
            return "一般 - 风险收益比偏低，需谨慎"
        else:
            return "较差 - 风险收益比不佳，不建议交易"

    def get_market_indicators(query: str = "") -> str:
        """
        提供常用技术指标说明
        """
        indicators = {
            "趋势指标": {
                "移动平均线 (MA)": {
                    "说明": "平滑价格数据，识别趋势方向",
                    "用法": "MA50 和 MA200 金叉看涨，死叉看跌",
                    "周期": "短期(5-20), 中期(50-100), 长期(200)"
                },
                "MACD": {
                    "说明": "指数平滑异同移动平均线",
                    "用法": "MACD 线穿过信号线向上为买入信号",
                    "组成": "快线(12), 慢线(26), 信号线(9)"
                }
            },
            "震荡指标": {
                "RSI": {
                    "说明": "相对强弱指数，衡量价格变动速度",
                    "用法": "RSI>70 超买，RSI<30 超卖",
                    "周期": "通常使用 14 周期"
                },
                "随机指标 (KDJ)": {
                    "说明": "衡量价格在一定周期内的相对位置",
                    "用法": "K 值和 D 值交叉作为买卖信号",
                    "范围": "0-100，80 以上超买，20 以下超卖"
                }
            },
            "波动率指标": {
                "布林带": {
                    "说明": "基于标准差的波动率指标",
                    "用法": "价格触及上轨超买，触及下轨超卖",
                    "组成": "中轨(MA20), 上下轨(±2倍标准差)"
                },
                "ATR": {
                    "说明": "平均真实波幅，衡量市场波动性",
                    "用法": "设置止损距离的参考",
                    "周期": "通常使用 14 周期"
                }
            }
        }

        return json.dumps(indicators, ensure_ascii=False, indent=2)

    return [
        Tool(
            name="get_trading_strategy",
            func=get_trading_strategy,
            description="提供加密货币交易策略建议，包括技术分析方法、风险管理原则等。输入：代币ID。当用户询问交易策略、如何交易时使用。"
        ),
        Tool(
            name="calculate_risk_reward",
            func=calculate_risk_reward,
            description="计算交易的风险收益比。输入格式：'入场价格,目标价格,止损价格'（如 '100,120,95'）。当用户需要评估交易风险时使用。"
        ),
        Tool(
            name="get_market_indicators",
            func=get_market_indicators,
            description="提供常用技术指标的说明和用法。当用户询问技术指标、如何分析时使用。"
        )
    ]


# 便捷函数
def get_trading_strategy_tool() -> Tool:
    """获取交易策略工具"""
    return create_trading_tools()[0]


def calculate_risk_reward_tool() -> Tool:
    """风险收益计算工具"""
    return create_trading_tools()[1]
