#!/usr/bin/env python
"""Django 的命令行管理工具。

用法:在项目根目录执行 `python manage.py <子命令>`,常用子命令:
    runserver        启动本地开发服务器
    migrate          把模型变更应用到数据库
    createsuperuser  创建可登录 /admin/ 的管理员账号
    shell            进入已加载 Django 配置的交互式 Python 环境
"""
import os
import sys


def main():
    """执行命令行参数指定的管理命令。"""
    # 告诉 Django 使用哪个配置文件,即 ll_project/settings.py
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'll_project.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # 把命令行参数(如 ['manage.py', 'runserver'])交给 Django 解析执行
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()