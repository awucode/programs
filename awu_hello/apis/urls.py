from django.urls import path

from . import views

app_name = 'apis'

urlpatterns = [
    path('mcmdpkg/<str:name>', views.mcmd_pkg, name='mcmdpkg'),
    path('mcmdpkglist/', views.mcmd_pkg_list, name='mcmdpkglist'),
    path('mcmdupdate/<str:ver>',views.mcmd_update,name='mcmdupdate'),
    
]