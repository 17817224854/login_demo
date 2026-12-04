import pytest


# 模拟登录逻辑：真实项目里这里替换成调用被测接口
def login(username, password):
    if not username:
        return {"success": False, "message": "账号不能为空"}
    if not password:
        return {"success": False, "message": "密码不能为空"}
    if username == "admin" and password == "123456":
        return {"success": True, "message": "登录成功"}
    return {"success": False, "message": "账号或密码错误"}


# 10 条用例数据：(账号, 密码, 期望是否成功, 期望提示信息)
login_cases = [
    ("admin",  "123456", True,  "登录成功"),
    ("admin",  "wrong",  False, "账号或密码错误"),
    ("user01", "123456", False, "账号或密码错误"),
    ("",       "123456", False, "账号不能为空"),
    ("admin",  "",       False, "密码不能为空"),
    ("",       "",       False, "账号不能为空"),
    ("ADMIN",  "123456", False, "账号或密码错误"),
    ("admin ", "123456", False, "账号或密码错误"),
    ("user02", "abcdef", False, "账号或密码错误"),
    ("root",   "123456", False, "账号或密码错误"),
]


# 标记：带 smoke 标记的用例可被 pytest -m smoke 筛选出来
@pytest.mark.smoke
# 参数化：一组数据自动跑一条用例，10 组数据就是 10 条用例
@pytest.mark.parametrize(
    "username,password,expected_success,expected_msg",
    login_cases
)
def test_login(username, password, expected_success, expected_msg, mock_token):
    # 形参里写 mock_token，即表示这条用例使用了上面的 fixture
    result = login(username, password)
    assert result["success"] is expected_success
    assert result["message"] == expected_msg
