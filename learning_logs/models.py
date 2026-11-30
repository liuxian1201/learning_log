# Django 数据模型 - 定义应用的数据结构
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Topic(models.Model):
    """
    用户学习的主题模型
    - 表示一个学习主题，如"Python"、"Django"等
    - 与 Entry 模型构成一对多关系
    """
    text = models.CharField(max_length=200)  # 主题名称，最大长度200字符
    date_added = models.DateTimeField(auto_now_add=True)  # 创建时间，自动设置为当前时间
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """返回模型的字符串表示，用于管理后台和终端显示"""
        return self.text

class Entry(models.Model):
    """
    学到的有关某个主题的具体知识
    - 每个 Entry 关联到一个 Topic
    - Topic 可以有多个 Entry（一对多关系）
    """
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)  # 外键，关联 Topic；主题删除时级联删除条目
    text = models.TextField()  # 条目正文，不限长度
    date_added = models.DateTimeField(auto_now_add=True)  # 创建时间，自动设置为当前时间

    class Meta:
        verbose_name_plural = 'entries'  # 管理后台中的复数显示名称

    def __str__(self):
        """返回条目的字符串表示，过长的文本会截断并省略号结尾"""
        if len(self.text) >= 50:
            return f"{self.text[:50]}..."
        else:
            return  self.text

