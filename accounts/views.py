"""accounts 应用的视图。

本应用不需要自定义视图:登录、注销、修改密码等页面全部由
django.contrib.auth 内置的认证视图提供(路由见 accounts/urls.py)。
以后若要添加注册、个人资料等页面,在这里编写视图函数即可。
"""
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

def register(request):
    """注册新用户"""
    if request.method != 'POST':
        #  显示空的注册表单
        form = UserCreationForm()
    else:
        #  处理填写好的表单
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            #  让用户自动登录，再重定向到主页
            login(request, new_user)
            return redirect('learning_logs:index')

    #  显示空表单或指出表单无效
    context = {'form': form}
    return render(request, 'registration/register.html', context)

