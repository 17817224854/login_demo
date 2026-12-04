# conftest.py
import pytest

# session 级：测试会话全程不变，基础地址
@pytest.fixture(scope="session")
def base_url():
    return "https://demo-api.example.com"

# module 级：这个测试模块内复用的 mock token
@pytest.fixture(scope="module")
def mock_token():
    return "mock_abc_123_token"
