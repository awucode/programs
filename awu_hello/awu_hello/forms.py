# forms.py
from django import forms
from .models import *

class MsgForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['text']  # 添加 'name' 字段
        labels = {
            ''''name': 'Your Name',  # 设置标签'''
            'text': 'Message Content'
        }

class WordForm(forms.ModelForm):
    class Meta:
        model = Word
        fields = ['title','word']  # 添加 'name' 字段
        labels = {
            ''''name': 'Your Name',  # 设置标签'''
            'title': 'Word Title',
            'word': 'Word Content'
        }