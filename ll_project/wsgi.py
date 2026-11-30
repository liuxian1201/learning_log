"""
WSGI config for ll_project project.

把项目暴露为 WSGI 应用,供 Gunicorn、uWSGI 等生产服务器调用;
模块级变量 application 就是服务器要加载的入口。

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

# 指定项目使用的 settings 模块
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'll_project.settings')

# 创建 WSGI 应用对象,交给 Web 服务器调用
application = get_wsgi_application()