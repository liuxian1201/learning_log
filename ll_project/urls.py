"""
URL configuration for ll_project project.

项目的根级 URL 配置:所有请求先到这里,再分发给各个应用。
Django 默认生成的示例文档见：https://docs.djangoproject.com/en/6.1/topics/http/urls/
"""
# Django 自带管理后台模块
from django.contrib import admin
# path 用于定义 URL 模式,include 用于引入其他应用的 URL 配置
from django.urls import path, include

urlpatterns = [
    # Django 自带管理后台:访问 /admin/
    path('admin/', admin.site.urls),
    # 认证相关页面:/accounts/login/、/accounts/logout/ 等,
    # 交给 accounts 应用(它又转发给 django.contrib.auth 的内置路由)
    path('accounts/', include('accounts.urls')),
    # 其余路径全部交给 learning_logs 应用处理:
    # 根路径 '' 匹配后,include() 会继续匹配 learning_logs/urls.py 中的子路径
    path('', include('learning_logs.urls')),
]