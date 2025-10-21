from django.contrib import admin

# Register your models here.

from .models import Message,Word

admin.site.register(Message)
admin.site.register(Word)