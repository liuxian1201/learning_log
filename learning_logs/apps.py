"""learning_logs 应用的配置类。"""
from django.apps import AppConfig


class LearningLogsConfig(AppConfig):
    # 应用的 Python 包名,必须与 settings.py 中 INSTALLED_APPS 里的 'learning_logs' 一致
    name = 'learning_logs'