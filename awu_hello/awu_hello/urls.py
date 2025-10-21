from django.urls import path

from . import views

app_name = 'awu_hello'

urlpatterns = [
    # home
    path('',views.index,name='index'),
    # message
    path('Messages/',views.messages,name='messages'),
    path('new_msg/',views.new_msg,name='new_msg'),
    path('delete_msg/<int:msg_id>/',views.delete_msg,name='delete_msg'),
    #open source
    path('open_source/',views.open_source,name='open_source'),
    #words
    path('words/',views.words,name='words'),
    path('words/<int:word_id>/',views.word_detail,name='word_detail'),
    path('delete_word/<int:word_id>/',views.delete_word,name='delete_word'),
    path('edit_word/<int:word_id>/',views.edit_word,name='edit_word'),
    path('add_word',views.add_word,name='add_word'),

    
]