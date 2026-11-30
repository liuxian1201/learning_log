"""表单定义:用 ModelForm 把数据库模型自动转换成网页表单。

ModelForm 会根据指定的模型字段自动生成 HTML 控件、校验规则和默认值,
视图(new_topic / new_entry / edit_entry)只需实例化它,并调用 is_valid() / save()。
"""
from django import forms

from .models import Topic, Entry


class TopicForm(forms.ModelForm):
    """添加/编辑主题的表单,字段由 Topic 模型推导而来。"""

    class Meta:
        model = Topic
        # 只暴露 text 字段;date_added 是 auto_now_add,由模型自动填写
        fields = ['text']
        # 标签设为空字符串,页面上就不会重复显示 "Text:"(标题已在模板里写了)
        labels = {'text': ''}


class EntryForm(forms.ModelForm):
    """添加/编辑学习条目的表单,字段由 Entry 模型推导而来。"""

    class Meta:
        model = Entry
        # 只让用户填写正文;所属主题由视图通过 new_entry.topic = topic 指定
        fields = ['text']
        labels = {'text': ''}
        # 把默认的单行输入框换成多行文本域,宽度设为 80 个字符
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}