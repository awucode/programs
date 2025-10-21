from django.shortcuts import HttpResponse
from django.conf import settings
import os
import json


# Create your views here.

def mcmd_pkg(request , name):
    try:
        path = os.path.join(settings.STATICFILES_DIRS[0], 'apis/mcmd_pkg/' , name)
        print(path)
        file = open(path, 'r')
        data = file.read()
        file.close()
        return HttpResponse(data)
    except:
        return HttpResponse("File not found")
    
def mcmd_pkg_list(request):
    try:
        path = os.path.join(settings.STATICFILES_DIRS[0], 'apis/mcmd_pkg/')
        print(path)
        files = os.listdir(path)
        data = json.dumps(files)
        return HttpResponse(data)
    except:
        return HttpResponse("No files found")
    
def mcmd_update(request,ver):
    try:
        path = os.path.join(settings.STATICFILES_DIRS[0], 'apis/mcmd_version/'+ver+".zip")
        print(path)
        file = open(path, 'rb')
        response = HttpResponse(file.read(), content_type='application/zip')
        response['Content-Disposition'] = 'attachment; filename=v'+ver+".zip"
        file.close()
        return response
    except Exception as e:
        print(e)
        return HttpResponse("File not found")
    