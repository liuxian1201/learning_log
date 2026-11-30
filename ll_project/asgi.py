"""
ASGI config for ll_project project.

把项目暴露为 ASGI 应用,供 Uvicorn、Daphne 等异步服务器调用;
模块级变量 application 就是服务器要加载的入口。

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

# 指定项目使用的 settings 模块
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'll_project.settings')

# 创建 ASGI 应用对象,交给 Web 服务器调用
application = get_asgi_application()