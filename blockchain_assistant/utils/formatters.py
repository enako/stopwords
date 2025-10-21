"""
数据格式化工具
"""


def format_price(price: float, decimals: int = 2) -> str:
    """
    格式化价格

    Args:
        price: 价格
        decimals: 小数位数

    Returns:
        格式化的价格字符串
    """
    if price >= 1_000_000:
        return f"${price / 1_000_000:.{decimals}f}M"
    elif price >= 1_000:
        return f"${price / 1_000:.{decimals}f}K"
    else:
        return f"${price:.{decimals}f}"


def format_percentage(value: float, decimals: int = 2) -> str:
    """
    格式化百分比

    Args:
        value: 数值
        decimals: 小数位数

    Returns:
        格式化的百分比字符串
    """
    sign = "+" if value > 0 else ""
    return f"{sign}{value:.{decimals}f}%"


def format_market_cap(market_cap: float) -> str:
    """
    格式化市值

    Args:
        market_cap: 市值

    Returns:
        格式化的市值字符串
    """
    if market_cap >= 1_000_000_000_000:
        return f"${market_cap / 1_000_000_000_000:.2f}T"
    elif market_cap >= 1_000_000_000:
        return f"${market_cap / 1_000_000_000:.2f}B"
    elif market_cap >= 1_000_000:
        return f"${market_cap / 1_000_000:.2f}M"
    else:
        return f"${market_cap:.2f}"


def format_large_number(number: float, decimals: int = 2) -> str:
    """
    格式化大数字

    Args:
        number: 数字
        decimals: 小数位数

    Returns:
        格式化的数字字符串
    """
    if number >= 1_000_000_000_000:
        return f"{number / 1_000_000_000_000:.{decimals}f}T"
    elif number >= 1_000_000_000:
        return f"{number / 1_000_000_000:.{decimals}f}B"
    elif number >= 1_000_000:
        return f"{number / 1_000_000:.{decimals}f}M"
    elif number >= 1_000:
        return f"{number / 1_000:.{decimals}f}K"
    else:
        return f"{number:.{decimals}f}"
