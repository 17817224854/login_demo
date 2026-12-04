import pytest


# scope="session"：整个测试会话只创建一次，适合放 base_url、数据库连接这类全局公共数据
@pytest.fixture(scope="session")
def base_url():
    return "https://test-api.example.com"


# scope="function"：每条用例执行前新建一次（默认作用域），适合放每条用例独立的 mock 数据
@pytest.fixture(scope="function")
def mock_token():
    return "mock-token-123456"
