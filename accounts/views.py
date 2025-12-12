from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

def cadastro_view(request):
    if request.method == "GET":
        return render (request, 'accounts/cadastro.html')
    else:
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        user =  User.objects.filter(username=username).first()

        if user:
            return HttpResponse('Já existe um usuário com esse username')
        
        print ("DEBUG POST KEYS:", list(request.POST.keys()))
        print ("DEBUG PASSWORD VALUE:", request.POST.get('password'))
        user = User.objects.create_user(username=username, email=email, password=password)
        
        return redirect('accounts:login')


def login_view(request):
    if request.method =='GET':
        return render(request, 'login.html')
    else:
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            next_url = request.POST.get('next') or request.GET.get('next')
            return redirect(next_url or 'core:index')
        else:
            return render(request, 'login.html', {'error': 'Username ou senha inválidos'})