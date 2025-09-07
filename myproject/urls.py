"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
# http://127.0.0.1/
# http://127.0.0.1/app/

# http://127.0.0.1/create/
# http://127.0.0.1/read/1/
urlpatterns = [
    path('admin/', admin.site.urls), #장고가 기본적으로 가지고 있는 관리자 화면으로 이동하기 위한 라우팅
    #include를 사용하기 위해서 from django.urls import path, include 이렇게 import 해야함
    path('', include('myapp.urls'))#http://127.0.0.1/으로 들어갔을때 include 함수의 인자로 위임하려는 app의 이름 아래에 url.py를 사용한다는 뜻
    #admin이 아닌(path가 없는) 곳으로 접속했을 때 myapp에 있는 urls로 위임
]
