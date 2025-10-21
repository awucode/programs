from django.shortcuts import render,redirect,HttpResponse

from .forms import MsgForm, WordForm

from .models import Message

import json

from django.http import HttpResponseForbidden

from django.contrib.auth.decorators import login_required

# Create your views here.

Banned_words = ["sb","傻逼","人机","他妈","你妈","草","滚"]

def _keyword_filtering(text):
    for Banned_word in Banned_words:
        text = text.replace(Banned_word,"***")
    return text

def index(request):
    """home"""
    return render(request,'ah/index.html')

def messages(request):
    msgs=Message.objects.order_by('date_added')
    context={'msgs':msgs}
    return render(request,'ah/msgs.html',context)

def new_msg(request):
    if request.method == 'POST':
        form = MsgForm(request.POST)
        if form.is_valid():
            msg=form.save(commit=False)
            msg.text = _keyword_filtering(msg.text)
            msg.name = request.user.username
            print(msg.name)
            if request.user.is_authenticated:
                msg.name = request.user.username
            else:
                msg.name = "anonymous"
            msg.save()
            return redirect('awu_hello:messages')
    else:
        form = MsgForm()  # 初始化空表单
    
    # 确保传递 form 到模板
    context = {'form': form}
    
    return render(request, 'ah/new_msg.html', context)

# views.py
import os
from django.conf import settings
from django.shortcuts import render

@login_required
def open_source(request):
    # 1. 读取 JSON 文件（假设路径是 static/config.json）
    json_path = os.path.join(settings.STATICFILES_DIRS[0], 'downloads\\download.json')
    print(json_path)
    print(request)
    try:
        print(request)
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print("hello")
        print(request)
        
        # 3. 将数据传递给模板
        context = {'data': data}
        return render(request, 'ah/opensource.html', context=context)
    
    except Exception as e:
        return redirect('awu_hello:index')
        pass
    
def delete_msg(request, msg_id):
    if not request.user.is_superuser:
        return render(request, 'ah/permission.html')
    try:
        msg = Message.objects.get(id=msg_id)
        msg.delete()
        return redirect('awu_hello:messages')
    except:
        return redirect('awu_hello:messages')
    
from .models import Word

def words(request):
    words=Word.objects.order_by('date_added')
    context={'words':words}
    return render(request,'ah/words.html',context)

def word_detail(request, word_id):
    word=Word.objects.get(id=word_id)
    context={'word':word}
    return render(request,'ah/word_detail.html',context)

def delete_word(request, word_id):
    if not (request.user.is_superuser or request.user.username == Word.objects.get(id=word_id).author):
        return render(request, 'ah/permission.html')
    try:
        word = Word.objects.get(id=word_id)
        word.delete()
        return redirect('awu_hello:words')
    except:
        return redirect('awu_hello:words')
    
def edit_word(request, word_id):
    if not (request.user.is_superuser or request.user.username == Word.objects.get(id=word_id).author):
        return render(request, 'ah/permission.html')
    try:
        word = Word.objects.get(id=word_id)
        if request.method == 'POST':
            form = WordForm(request.POST, instance=word)
            if form.is_valid():
                form.save()
                return redirect('awu_hello:word_detail', word_id=word_id)
        else:
            form = WordForm(instance=word)
        context = {'form': form}
        return render(request, 'ah/edit_word.html', context)
    except:
        return redirect('awu_hello:words')
    
def add_word(request):
    if request.method == 'POST':
        form = WordForm(request.POST)
        if form.is_valid():
            word=form.save(commit=False)
            word.author = request.user.username if request.user.is_authenticated else "anonymous"
            word.save()
            return redirect('awu_hello:words')
    else:
        form = WordForm()  # 初始化空表单
    
    # 确保传递 form 到模板
    context = {'form': form}
    
    return render(request, 'ah/add_word.html', context)