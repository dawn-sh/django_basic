from django.urls import path
#myapp 패키지 안에 있는 views 모듈을 import 해야함
from myapp import views
urlpatterns = [
    #path('', views에 있는 index 값을 전해줘서 실행될 것이다)
    path('', views.index),
    path('create/', views.create),
    #path('read/1/', views.read)
    #path('read/1/', views.read)에서 'read/<id>/'로 넣어주면 id(값의 이름 변경가능) 바뀔 수 있는 값이 들어올 수 있다
    path('read/<id>/', views.read)
    #이렇게 하면 views에 있는 read 함수에 id(지정 가능한 값)을 넣어줌으로써 변경 가능
    #url에 적을때 http://127.0.0.1:8000/read/<id>/ <id>에 원하는 값을 넣어보면 변경 가능한 것을 확인 가능
    
    #차례대로 사용자가 홈(아무것도 없는 경로)로 들어왔을때 path('')
    #      사용자가 create/ 경로로 들어왔을때 path('create/')
    #      사용자가 read/1/ 경로로 들어왔을때 path('read/1/')
    #각각의 경로로 들어왔을때 views.py에 있는 index, create, read로 전달하기 위해서
]
