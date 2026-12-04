# 登录功能 pytest 测试示例

## 环境
- Python 3.12
- pytest 9.2.0

## 安装依赖
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 运行测试
```powershell
# 全部用例，详细输出
python -m pytest -v

# 按标记筛选（smoke）
python -m pytest -m smoke -v

# 短回溯
python -m pytest --tb=short -v

# 生成 junit XML 报告
python -m pytest --junitxml=report.xml
```

## 目录说明
- `conftest.py`：`base_url`（session 级）、`mock_token`（function 级）两个 fixture
- `test_login.py`：10 条参数化登录用例，带 `smoke` 标记
- `pytest.ini`：注册 pytest 标记
- `report.xml`：测试报告产物
