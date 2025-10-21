# 测试说明

本目录包含区块链智能助理项目的单元测试。

## 测试文件

### test_market_data.py
测试市场数据源功能：
- 市场概况获取
- 代币价格查询
- 热门代币获取
- 代币详情查询
- 涨跌榜获取

### test_tools.py
测试 LangChain 工具：
- 市场工具创建
- 交易工具创建
- 工具调用功能
- 风险收益比计算

### test_formatters.py
测试数据格式化功能：
- 价格格式化
- 百分比格式化
- 市值格式化
- 大数字格式化

## 运行测试

### 运行所有测试
```bash
python -m pytest tests/
```

### 运行单个测试文件
```bash
python -m pytest tests/test_market_data.py
```

### 使用 unittest 运行
```bash
python -m unittest tests.test_market_data
```

### 运行特定测试
```bash
python -m pytest tests/test_market_data.py::TestMarketDataSource::test_get_coin_price
```

## 测试覆盖率

安装覆盖率工具：
```bash
pip install pytest-cov
```

运行带覆盖率的测试：
```bash
pytest --cov=blockchain_assistant tests/
```

生成 HTML 覆盖率报告：
```bash
pytest --cov=blockchain_assistant --cov-report=html tests/
```

## 注意事项

1. **API 限制**
   - 某些测试会调用真实的 API
   - 注意 API 请求频率限制
   - 考虑使用 mock 减少 API 调用

2. **网络依赖**
   - 部分测试需要网络连接
   - 网络不稳定可能导致测试失败
   - 可以使用 pytest 的 mark 跳过网络测试

3. **测试数据**
   - 测试使用真实的市场数据
   - 数据可能随时间变化
   - 某些断言可能需要调整

## Mock 测试示例

如果不想调用真实 API，可以使用 mock：

```python
from unittest.mock import patch, MagicMock

def test_with_mock(self):
    with patch('requests.Session.get') as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = {"bitcoin": {"usd": 50000}}
        mock_get.return_value = mock_response

        result = self.market.get_coin_price("bitcoin")
        self.assertEqual(result["bitcoin"]["usd"], 50000)
```

## CI/CD 集成

可以将测试集成到 CI/CD 流程中：

### GitHub Actions 示例
```yaml
name: Tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov
      - name: Run tests
        run: pytest --cov=blockchain_assistant tests/
```

## 添加新测试

创建新测试文件时，遵循以下规范：

1. 文件名以 `test_` 开头
2. 测试类继承 `unittest.TestCase`
3. 测试方法以 `test_` 开头
4. 使用有意义的测试名称
5. 添加必要的文档字符串

示例：
```python
import unittest

class TestNewFeature(unittest.TestCase):
    """新功能测试"""

    def setUp(self):
        """测试前准备"""
        pass

    def test_feature_works(self):
        """测试功能正常工作"""
        pass

    def tearDown(self):
        """测试后清理"""
        pass
```
