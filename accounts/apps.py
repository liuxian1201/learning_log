"""accounts 应用的配置类。"""
from django.apps import AppConfig


class AccountsConfig(AppConfig):
    # 应用的 Python 包名,必须与 settings.py 中 INSTALLED_APPS 里的 'accounts' 一致
    name = 'accounts'