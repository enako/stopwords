"""
配置加载工具
"""

import os
from typing import Optional, Dict, Any
from pathlib import Path
import json


def load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    """
    加载配置文件

    Args:
        config_path: 配置文件路径

    Returns:
        配置字典
    """
    if config_path and os.path.exists(config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    # 默认配置
    return {
        "model": {
            "name": "gpt-3.5-turbo",
            "temperature": 0.7,
            "max_tokens": 2000
        },
        "agent": {
            "verbose": True,
            "max_iterations": 5
        },
        "api": {
            "timeout": 30,
            "retry_attempts": 3
        }
    }


def get_env_var(var_name: str, default: Optional[str] = None) -> Optional[str]:
    """
    获取环境变量

    Args:
        var_name: 变量名
        default: 默认值

    Returns:
        变量值
    """
    return os.getenv(var_name, default)


def load_env_file(env_path: str = ".env"):
    """
    加载 .env 文件

    Args:
        env_path: .env 文件路径
    """
    if not os.path.exists(env_path):
        return

    with open(env_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                key, value = line.split('=', 1)
                os.environ[key.strip()] = value.strip()
