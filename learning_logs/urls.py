"""learning_logs 应用的 URL 配置。

每个 path() 把 URL 路径映射到一个视图函数,并起一个名字(name)。
模板中用 {% url 'learning_logs:名字' 参数 %} 反向生成 URL,
这样以后修改路径时不必再去改模板。
"""
from django.urls import path

from . import views

# 命名空间:与 path() 里的 name 组合成 'learning_logs:index' 这样的完整名称
app_name = 'learning_logs'

urlpatterns = [
    # 主页:路径为空,即网站根地址
    path('', views.index, name='index'),
    # 主题列表页:显示所有主题
    path('topics/', views.topics, name='topics'),
    # 主题详情页:<int:topic_id> 会捕获路径中的整数,作为参数传给视图
    path('topics/<int:topic_id>/', views.topic, name='topic'),
    # 添加新主题的页面
    path('new_topic/', views.new_topic, name='new_topic'),
    # 为指定主题添加新条目的页面
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),
    # 编辑指定条目的页面
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),
]