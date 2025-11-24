"""
登录功能模块
"""
from .user import User
def login(username, password, user_database):
    user = user_database.get(username)
    if user and user.authenticate(password):
        return True, f"用户 {username} 登录成功"
    return False, "用户名或密码错误"
