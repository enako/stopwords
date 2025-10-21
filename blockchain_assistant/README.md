# 区块链智能助理

基于 LangChain 的加密货币市场分析和交易策略智能助理。

## 功能特性

### 1. 市场行情分析
- 实时获取加密货币价格
- 市场整体概况和趋势分析
- 热门代币追踪
- 涨跌幅排行榜
- 代币详细信息查询

### 2. 加密货币新闻
- 最新加密货币资讯
- 新闻情绪分析
- 特定代币相关新闻
- 市场热点追踪

### 3. 代币研究
- 基本面分析
- 市值和供应量信息
- 价格历史和趋势
- 项目描述和评估

### 4. 链上数据分析
- Gas 价格查询
- 钱包余额查询
- 代币转账记录
- 聪明钱行为分析（需配置专业 API）

### 5. 交易策略
- 交易策略建议
- 风险收益比计算
- 技术指标说明
- 风险管理原则

## 项目结构

```
blockchain_assistant/
├── agents/              # 智能代理
│   └── blockchain_agent.py
├── chains/             # LangChain 链
│   ├── market_analysis_chain.py
│   └── news_summary_chain.py
├── data_sources/       # 数据源集成
│   ├── market_data.py  # 市场数据（CoinGecko）
│   ├── news_data.py    # 新闻数据（CryptoPanic）
│   └── onchain_data.py # 链上数据（Etherscan/BSCScan）
├── tools/              # LangChain 工具
│   ├── market_tools.py
│   ├── news_tools.py
│   ├── onchain_tools.py
│   └── trading_tools.py
├── utils/              # 工具函数
│   ├── config_loader.py
│   └── formatters.py
├── config/             # 配置文件
│   └── config.json
└── main.py            # 主程序入口
```

## 数据源说明

### 免费数据源
- **CoinGecko**: 市场数据（免费，无需 API key）
- **公开区块链浏览器**: 链上数据查询

### 可选付费数据源
- **CoinGecko Pro**: 更高的请求限额和更多功能
- **CryptoPanic**: 加密货币新闻聚合
- **Etherscan**: 以太坊链上数据
- **BSCScan**: BSC 链上数据

## 工具列表

| 工具名称 | 功能描述 |
|---------|---------|
| get_market_overview | 获取市场整体概况 |
| get_coin_price | 获取代币价格 |
| get_trending_coins | 获取热门代币 |
| get_coin_details | 获取代币详细信息 |
| get_top_gainers_losers | 获取涨跌幅排行 |
| get_latest_news | 获取最新新闻 |
| get_sentiment_analysis | 市场情绪分析 |
| get_gas_price | 获取 Gas 价格 |
| analyze_smart_money | 聪明钱分析 |
| get_wallet_balance | 查询钱包余额 |
| get_trading_strategy | 获取交易策略 |
| calculate_risk_reward | 计算风险收益比 |
| get_market_indicators | 技术指标说明 |

## 使用示例

### 查询市场行情
```
用户：比特币现在多少钱？
助理：[调用 get_coin_price 工具获取当前价格]
```

### 分析代币
```
用户：帮我分析一下以太坊
助理：[调用 get_coin_details 获取详细信息并进行分析]
```

### 获取交易建议
```
用户：给我一些比特币的交易策略
助理：[调用 get_trading_strategy 提供策略建议]
```

### 计算风险收益
```
用户：我想在 40000 买入比特币，目标 45000，止损 38000，风险收益比怎么样？
助理：[调用 calculate_risk_reward 计算并评估]
```

## 技术栈

- **LangChain**: 构建智能代理和工具链
- **OpenAI GPT**: 语言模型
- **CoinGecko API**: 市场数据
- **CryptoPanic API**: 新闻数据
- **Etherscan/BSCScan API**: 链上数据

## 注意事项

1. **免责声明**: 本工具仅供学习和研究使用，提供的信息不构成投资建议
2. **API 限制**: 免费 API 有请求频率限制，建议合理使用
3. **数据准确性**: 数据来源于第三方 API，请以实际交易平台为准
4. **风险警示**: 加密货币投资存在高风险，请谨慎决策

## 扩展建议

### 功能扩展
- 添加更多技术指标计算
- 集成更多数据源（Dune Analytics、Nansen 等）
- 实现价格预测模型
- 添加投资组合管理功能
- 实现自动化交易策略回测

### 性能优化
- 添加数据缓存机制
- 实现异步 API 调用
- 使用向量数据库存储历史数据
- 优化提示词以减少 token 消耗

### 用户体验
- 开发 Web 界面
- 添加可视化图表
- 实现多语言支持
- 添加语音交互功能
