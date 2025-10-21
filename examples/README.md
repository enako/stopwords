# 示例代码说明

本目录包含区块链智能助理的各种使用示例。

## 示例列表

### 1. simple_query.py
**简单查询示例**

演示最基本的使用方法，包括：
- 查询代币价格
- 查看热门代币
- 查看涨跌幅排行

运行方式：
```bash
python examples/simple_query.py
```

### 2. market_analysis.py
**市场分析示例**

演示如何直接使用数据源进行市场分析：
- 获取市场整体概况
- 查询特定代币价格
- 获取热门代币列表
- 查看涨跌幅排行

运行方式：
```bash
python examples/market_analysis.py
```

特点：
- 不需要 OpenAI API（仅需 CoinGecko）
- 展示数据格式化功能
- 适合集成到其他应用

### 3. trading_strategy.py
**交易策略示例**

演示交易策略相关功能：
- 获取交易策略建议
- 计算风险收益比
- 了解技术指标

运行方式：
```bash
python examples/trading_strategy.py
```

### 4. custom_agent.py
**自定义代理示例**

演示如何创建和配置自定义的智能助理：
- 配置不同的模型（GPT-3.5/GPT-4）
- 调整温度参数
- 启用/禁用详细日志
- 配置多个 API 密钥

运行方式：
```bash
python examples/custom_agent.py
```

## 运行前准备

1. 安装依赖：
```bash
pip install -r requirements.txt
```

2. 配置环境变量：
```bash
cp .env.example .env
# 编辑 .env 文件，至少设置 OPENAI_API_KEY
```

3. 运行示例：
```bash
python examples/[示例文件名].py
```

## 示例说明

### 最小配置
如果只想快速体验，只需要：
1. 设置 `OPENAI_API_KEY`
2. 运行 `simple_query.py`

### 完整功能
要体验所有功能，建议配置：
- `OPENAI_API_KEY` (必需)
- `COINGECKO_API_KEY` (可选，免费版也可用)
- `CRYPTOPANIC_API_KEY` (可选，用于新闻)
- `ETHERSCAN_API_KEY` (可选，用于链上数据)

### 无需 AI 模型
如果只想使用数据查询功能（不需要对话），可以运行：
```bash
python examples/market_analysis.py
```
这个示例不需要 OpenAI API 密钥。

## 自定义和扩展

所有示例代码都可以作为您自己项目的起点：

1. **集成到现有项目**
   - 复制相关代码
   - 修改导入路径
   - 根据需要调整参数

2. **创建新的工具**
   - 参考 `tools/` 目录下的代码
   - 创建新的数据源或工具
   - 在代理中注册新工具

3. **自定义提示词**
   - 编辑 `agents/blockchain_agent.py`
   - 修改 `template` 变量
   - 调整代理行为

## 注意事项

1. **API 限制**
   - 免费 API 有请求频率限制
   - 建议添加适当的延迟
   - 考虑实现缓存机制

2. **数据准确性**
   - 数据来自第三方 API
   - 可能存在延迟或错误
   - 关键决策请多方验证

3. **安全性**
   - 不要将 API 密钥提交到版本控制
   - 使用 `.gitignore` 忽略 `.env` 文件
   - 定期轮换 API 密钥

## 获取帮助

如果遇到问题：
1. 检查 `.env` 文件配置
2. 查看错误信息
3. 启用 `--verbose` 模式查看详细日志
4. 参考主项目的 README 文档
