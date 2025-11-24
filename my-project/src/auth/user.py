"""
用户认证模块
"""
class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
    def authenticate(self, input_password):
        return self.password == input_password
    def __str__(self):
        return f"User: {self.username}"
