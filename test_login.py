# test_login.py
import pytest

# 模拟登录逻辑，真实项目替换成 requests.post
def login(username, password):
    valid_user = {"user01": "pass01"}
    if username in valid_user and valid_user[username] == password:
        return {"code": 200, "msg": "success"}
    return {"code": 400, "msg": "fail"}
@pytest.mark.smoke
# 10 组数据：username, password, expect_msg
@pytest.mark.parametrize(
    "username, password, expect_msg",
    [
        ("user01", "pass01", "success"),
        ("user01", "wrong", "fail"),
        ("", "pass01", "fail"),
        ("user01", "", "fail"),
        ("", "", "fail"),
        ("user99", "pass01", "fail"),
        ("user01", "1234567890123456", "fail"),
        ("user@#$", "pass01", "fail"),
        (" USER01 ", "pass01", "fail"),
        ("user01", " PASS01 ", "fail"),
    ]
)
def test_login_case(username, password, expect_msg, base_url, mock_token):
    # base_url、mock_token 自动注入 fixture
    resp = login(username, password)
    assert resp["msg"] == expect_msg
