"""accounts 应用的 URL 配置。

把认证相关的请求全部交给 django.contrib.auth 自带视图处理,
因此不需要自己编写登录/注销逻辑。include('django.contrib.auth.urls')
会注册诸如以下路由:
    login/            登录页(默认使用 registration/login.html 模板)
    logout/           注销(必须用 POST 提交,见 base.html)
    password_change/  修改密码
    password_reset/   重置密码
"""
from django.urls import path, include
from . import views

# 命名空间:模板中可用 {% url 'accounts:login' %} 引用这里的 URL
app_name = 'accounts'

urlpatterns = [
    # 在 /accounts/ 前缀下挂载全部内置认证路由
    path('', include('django.contrib.auth.urls')),
    path('register/', views.register, name='register'),
]