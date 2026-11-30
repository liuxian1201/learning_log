# Django 视图函数 - 处理应用的业务逻辑并返回页面
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404
from .models import Topic, Entry
from .forms import TopicForm, EntryForm


def index(request):
    """
    学习笔记的主页视图
    - 不查询数据库,只渲染静态的介绍页面
    """
    return render(request, 'learning_logs/index.html')

@login_required
def topics(request):
    """
    显示当前用户所有主题的视图
    - 只查询 owner 为当前登录用户的 Topic,按添加时间升序排列(最早添加的在前)
    - 通过 context 把查询结果交给模板渲染
    """
    # 只看自己的主题:不同用户的主题互相不可见
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    # 上下文字典:键名就是模板中可以直接使用的变量名
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)

@login_required
def topic(request, topic_id):
    """
    显示单个主题及其所有条目的视图
    - topic_id 由 urls.py 中的 <int:topic_id> 捕获后作为参数传入
    - 条目按添加时间降序排列(最新的在前)
    """
    # 取出指定主题;若 ID 不存在,这里会抛出 Topic.DoesNotExist
    topic = Topic.objects.get(id=topic_id)
    # 确认主题属于当前用户,否则直接 404(看不到内容,也不暴露它是否存在)
    if topic.owner != request.user:
        raise Http404
    # entry_set 是 Django 为外键自动生成的反向查询管理器,
    # 等价于 Entry.objects.filter(topic=topic);'-date_added' 表示降序
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)

@login_required
def new_topic(request):
    """添加新主题:GET 显示空表单,POST 校验并保存"""
    if request.method != 'POST':
        # 初次访问(或非 POST):创建一个空白表单
        form = TopicForm()
    else:
        # 用提交上来的数据构造表单,由 Django 执行字段校验
        form = TopicForm(data=request.POST)
        if form.is_valid():
            # commit=False:先生成 Topic 对象但暂不写入数据库,
            # 因为表单里只有 text,还需要补上它所属的用户
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()  # 补全 owner 后真正写入数据库
            return redirect('learning_logs:topics')  # 重定向到主题列表页

    # 显示空表单;若校验失败,也会带着错误信息和用户已填内容重新渲染
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)

@login_required
def new_entry(request, topic_id):
    """在特定主题下添加新条目"""
    topic = Topic.objects.get(id=topic_id)
    if topic.owner != request.user:
        raise Http404

    if request.method != 'POST':
        # 初次访问:创建一个空白表单
        form = EntryForm()
    else:
        form = EntryForm(data=request.POST)
        if form.is_valid():
            # commit=False:先生成 Entry 对象但暂不写入数据库,
            # 因为表单里只有 text,还需要补上它所属的 topic
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()  # 补全外键后真正写入数据库
            return redirect('learning_logs:topic', topic_id=topic_id)

    context = {'topic': topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)

@login_required
def edit_entry(request, entry_id):
    """编辑既有条目:GET 预填表单,POST 校验并更新"""
    entry = Entry.objects.get(id=entry_id)
    topic = entry.topic  # 通过外键直接取到所属主题,用于页头链接和跳转
    if topic.owner != request.user:
        raise Http404

    if request.method != 'POST':
        # instance=entry:告诉表单这是"编辑已有对象",字段会自动填入当前值
        form = EntryForm(instance=entry)
    else:
        # 同时传入 instance 和 data:用新数据更新原对象,而不是新建一条
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()  # 更新已有记录
            return redirect('learning_logs:topic', topic_id=topic.id)

    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)