from django.shortcuts import render, HttpResponse

# Create your views here.
# views에다가 클라이언트로 전달하기 위한 함수 def index():
# index는 약속이 있다 첫번째 파라미터의 인자로 요청과 관련된 여러가지 정보가 들어오도록 약속된 객체가 전달해주도록 되어있다
# 그러므로 def index(request): 적었지만 인자로 들어간 request는 아무 단어나 써도 괜찮지만 관습적으론 request 사용
def index(request):
    return HttpResponse('Welcome!')
#우리가 처리한 결과를 클라이언트로 보내줄 때 return값을 보내줌
#Http를 이용해서 응답을 하겠다는 의미로 HttpResponse()객체 이용
# HttpResponse() 객체를 이용하기 위해서는 import 필요
# HttpResponse() 안에 전송하고 싶은 값을 입력 ex)HttpResponse('Welcome!')

def create(request):
    return HttpResponse('Create')

def read(request, id):
    return HttpResponse('Read!'+id)