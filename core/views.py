from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.db.models import F
from django.views import generic
from django.utils import timezone 
from .models import Question, Choice
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin


# Lista as perguntas já publicadas (não mostra perguntas futuras)
class IndexView(generic.ListView):
    template_name = "core/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """
        Retorna as cinco perguntas mais recentes que já foram publicadas.
        """
        return (
            Question.objects
            .filter(pub_date__lte=timezone.now())
            .order_by("-pub_date")[:5]
        )


# Mostra os detalhes de uma pergunta específica
class DetailView(generic.DetailView):
    model = Question
    template_name = "core/detail.html"
    login_url = "accounts:login"  # exige login
    redirect_field_name = "next"

    def get_queryset(self):
        """
        Garante que perguntas futuras não sejam exibidas.
        """
        return Question.objects.filter(pub_date__lte=timezone.now())


# Exibe o resultado da votação de uma pergunta
class ResultsView(generic.DetailView):
    model = Question
    template_name = "core/results.html"
    login_url = "accounts:login"
    redirect_field_name = "next"


# Registra o voto do usuário em uma escolha
@login_required(login_url="accounts:login")
def vote(request, question_id):
    # Obtém a pergunta ou retorna 404 se não existir
    question = get_object_or_404(Question, pk=question_id)

    try:
        # Tenta recuperar a escolha enviada pelo formulário
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Caso nenhuma opção seja selecionada, volta para a página com erro
        return render(
            request,
            "core/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        # Incrementa votos de forma segura no banco
        selected_choice.votes = F("votes") + 1
        selected_choice.save()

        # Redireciona para a página de resultados
        return HttpResponseRedirect(
            reverse("core:results", args=(question.id,))
        )
