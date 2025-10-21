#!/usr/bin/env python3
"""
区块链智能助理启动脚本
"""

import sys
import os

# 将项目根目录添加到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from blockchain_assistant.main import main

if __name__ == "__main__":
    main()
