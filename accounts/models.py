"""accounts 应用的数据模型。

本应用只负责用户认证,直接使用 django.contrib.auth 内置的 User 模型,
因此暂时不需要定义自己的模型。
若以后要扩展用户信息(头像、个人简介等),可以在这里新增 Profile 模型。
"""
from django.db import models

# Create your models here.