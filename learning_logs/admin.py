# Django 管理后台注册 - 将模型注册到后台管理界面
from django.contrib import admin

# Register your models here.

# 导入应用中的数据模型
from learning_logs.models import Topic, Entry

# 注册 Topic 和 Entry 模型，使其在 /admin 界面中可管理（增删改查）
admin.site.register(Topic)
admin.site.register(Entry)
