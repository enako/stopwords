# 区块链智能助理 - 使用指南

## 简介

这是一个基于 LangChain 的区块链智能助理项目，可以帮助您：
- 查询加密货币市场行情
- 获取最新的加密货币新闻
- 深入研究特定代币
- 分析聪明钱（巨鲸）行为
- 获取交易策略建议

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 文件为 `.env`：

```bash
cp .env.example .env
```

编辑 `.env` 文件，至少配置以下必需项：

```bash
# 必需：OpenAI API 密钥
OPENAI_API_KEY=your_openai_api_key_here
```

可选配置（提升功能体验）：

```bash
# CoinGecko Pro API（可选，免费版也可使用）
COINGECKO_API_KEY=your_coingecko_key

# CryptoPanic 新闻 API（可选）
CRYPTOPANIC_API_KEY=your_cryptopanic_key

# Etherscan API（可选，用于链上数据）
ETHERSCAN_API_KEY=your_etherscan_key
```

### 3. 运行程序

```bash
python run_assistant.py
```

或使用参数启动：

```bash
python run_assistant.py --model gpt-4 --verbose
```

## 使用示例

### 示例 1: 查询市场行情

```
您: 比特币现在多少钱？

助理: [查询并返回比特币当前价格、24小时涨跌幅等信息]
```

### 示例 2: 获取热门代币

```
您: 现在哪些代币最火？

助理: [返回当前热门代币列表，包括名称、价格、涨幅等]
```

### 示例 3: 代币深度分析

```
您: 帮我详细分析一下以太坊

助理: [提供以太坊的市值、价格、供应量、历史表现等详细信息]
```

### 示例 4: 查询新闻

```
您: 最近有什么比特币的新闻？

助理: [返回最新的比特币相关新闻]
```

### 示例 5: 交易策略咨询

```
您: 给我一些加密货币交易的建议

助理: [提供交易策略建议，包括技术分析方法、风险管理等]
```

### 示例 6: 风险收益计算

```
您: 如果我在 30000 买入比特币，目标价 35000，止损 28000，风险收益比怎么样？

助理: [计算风险收益比并提供评估]
```

## API 密钥获取

### OpenAI API（必需）
1. 访问 https://platform.openai.com/
2. 注册账号并创建 API 密钥
3. 将密钥添加到 `.env` 文件

### CoinGecko API（可选）
- **免费版**: 无需 API 密钥即可使用基础功能
- **Pro 版**: 访问 https://www.coingecko.com/en/api/pricing 获取

### CryptoPanic API（可选）
1. 访问 https://cryptopanic.com/developers/api/
2. 注册并获取免费 API 密钥
3. 将密钥添加到 `.env` 文件

### Etherscan API（可选）
1. 访问 https://etherscan.io/apis
2. 注册并创建免费 API 密钥
3. 将密钥添加到 `.env` 文件

## 命令行参数

```bash
python run_assistant.py [选项]

选项：
  --model MODEL          OpenAI 模型名称（默认：gpt-3.5-turbo）
  --temperature TEMP     模型温度参数（默认：0.7）
  --verbose             显示详细日志
  --config CONFIG        配置文件路径
```

## 功能模块

### 1. 市场数据模块 (`data_sources/market_data.py`)
- 市场整体概况
- 代币价格查询
- 热门代币追踪
- 涨跌幅排行
- 代币详细信息

### 2. 新闻数据模块 (`data_sources/news_data.py`)
- 最新加密货币新闻
- 新闻搜索
- 市场情绪分析

### 3. 链上数据模块 (`data_sources/onchain_data.py`)
- Gas 价格查询
- 钱包余额查询
- 代币转账记录
- 聪明钱分析

### 4. 交易工具模块 (`tools/trading_tools.py`)
- 交易策略建议
- 风险收益比计算
- 技术指标说明

## 项目架构

```
区块链智能助理
│
├── 数据层
│   ├── CoinGecko API (市场数据)
│   ├── CryptoPanic API (新闻)
│   └── 区块链浏览器 API (链上数据)
│
├── 工具层
│   ├── 市场工具 (13 个工具)
│   ├── 新闻工具
│   ├── 链上工具
│   └── 交易工具
│
├── 代理层
│   └── ReAct 代理 (推理和行动循环)
│
└── 用户界面
    └── CLI 命令行界面
```

## 常见问题

### Q1: 如何使用兼容 OpenAI 的 API？

在 `.env` 文件中设置：
```bash
OPENAI_API_KEY=your_api_key
OPENAI_API_BASE=https://your-compatible-api-endpoint.com/v1
```

### Q2: 免费版本可以使用哪些功能？

即使不配置任何付费 API，您也可以使用：
- CoinGecko 免费 API 获取市场数据
- 基本的交易策略建议
- 技术指标说明

### Q3: 如何提高响应速度？

1. 使用更快的模型（如 gpt-3.5-turbo）
2. 减少 `--verbose` 日志输出
3. 配置 API 密钥以获取更快的数据访问

### Q4: 数据更新频率是多少？

- 市场价格：实时（调用时获取）
- 新闻：实时
- 链上数据：取决于区块链浏览器的更新频率

## 开发和扩展

### 添加新的数据源

1. 在 `data_sources/` 创建新的数据源模块
2. 在 `tools/` 创建对应的 LangChain 工具
3. 在 `agents/blockchain_agent.py` 中注册工具

### 自定义提示词

编辑 `agents/blockchain_agent.py` 中的 `template` 变量来自定义代理行为。

### 添加新的分析链

在 `chains/` 目录下创建新的链模块，参考现有的市场分析链和新闻摘要链。

## 免责声明

⚠️ **重要提示**

1. 本工具仅供教育和研究目的使用
2. 提供的信息不构成投资建议
3. 加密货币投资存在高风险，可能导致本金损失
4. 请在做出投资决策前咨询专业的财务顾问
5. 数据来源于第三方 API，准确性无法保证
6. 使用本工具产生的任何投资决策后果由用户自行承担

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License
