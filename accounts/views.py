from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


# Exibe o formulário de cadastro e cria um novo usuário
def cadastro_view(request):
    if request.method == "GET":
        return render(request, 'accounts/cadastro.html')
    
    # Dados enviados pelo formulário
    username = request.POST.get('username')
    email = request.POST.get('email')
    password = request.POST.get('password')

    # Verifica se já existe um usuário com o mesmo nome
    if User.objects.filter(username=username).exists():
        return render(request, 'accounts/cadastro.html', {
            'error': 'Já existe um usuário com esse nome.'
        })

    # Cria o usuário
    User.objects.create_user(username=username, email=email, password=password)

    # Após cadastrar, redireciona para a página de login
    return redirect('accounts:login')


# Autentica o usuário e realiza o login
def login_view(request):
    if request.method == "GET":
        # Renderiza o template correto dentro da pasta accounts
        return render(request, 'accounts/login.html')

    username = request.POST.get('username')
    password = request.POST.get('password')

    # Verifica se as credenciais estão corretas
    user = authenticate(username=username, password=password)

    if user is not None:
        login(request, user)

        # Se a página anterior exigia login, redireciona de volta para ela
        next_url = request.POST.get('next') or request.GET.get('next')
        return redirect(next_url or 'core:index')

    # Caso o login dê errado, devolve a página com erro
    return render(request, 'accounts/login.html', {
        'error': 'Username ou senha inválidos.'
    })


# Encerra a sessão do usuário
def logout_view(request):
    logout(request)
    return redirect('accounts:login')
