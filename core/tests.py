import datetime 

from django.test import TestCase
from django.utils import timezone
from django.urls import reverse 
from django.contrib.auth.models import User

from .models import Question


def create_question(question_text, days):
    """
    Cria uma pergunta com `question_text` e data de publicação ajustada
    para 'days' dias a partir de agora.
    Valores negativos criam perguntas no passado, positivos no futuro.
    """
    time = timezone.now() + datetime.timedelta(days=days)
    return Question.objects.create(question_text=question_text, pub_date=time)


# ----------------------------
# Testes do modelo Question
# ----------------------------
class QuestionModelTests(TestCase):

    def test_was_published_recently_with_future_question(self):
        """
        was_published_recently() deve retornar False para perguntas com pub_date no futuro.
        """
        time = timezone.now() + datetime.timedelta(days=30)
        future_question = Question(pub_date=time)
        self.assertIs(future_question.was_published_recently(), False)
    
    def test_was_published_recently_with_old_question(self):
        """
        was_published_recently() deve retornar False para perguntas publicadas há mais de 1 dia.
        """
        time = timezone.now() - datetime.timedelta(days=1, seconds=1)
        old_question = Question(pub_date=time)
        self.assertIs(old_question.was_published_recently(), False)

    def test_was_published_recently_with_recent_question(self):
        """
        was_published_recently() deve retornar True para perguntas publicadas nas últimas 24 horas.
        """
        time = timezone.now() - datetime.timedelta(hours=23, minutes=59, seconds=59)
        recent_question = Question(pub_date=time)
        self.assertIs(recent_question.was_published_recently(), True)


# ----------------------------
# Testes da IndexView
# ----------------------------
class QuestionIndexViewTests(TestCase):

    def test_no_questions(self):
        """
        Se não houver perguntas, deve ser exibida a mensagem apropriada.
        """
        response = self.client.get(reverse("core:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No questions are available.")
        self.assertQuerySetEqual(response.context["latest_question_list"], [])

    def test_past_question(self):
        """
        Perguntas com pub_date no passado devem aparecer na página inicial.
        """
        question = create_question(question_text="Past question.", days=-30)
        response = self.client.get(reverse("core:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [question],
        )

    def test_future_question(self):
        """
        Perguntas com pub_date no futuro não devem aparecer na página inicial.
        """
        create_question(question_text="Future question.", days=30)
        response = self.client.get(reverse("core:index"))
        self.assertContains(response, "No questions are available.")
        self.assertQuerySetEqual(response.context["latest_question_list"], [])       

    def test_future_question_and_past_question(self):
        """
        Se houver perguntas futuras e passadas, apenas as passadas devem ser exibidas.
        """
        question = create_question(question_text="Past question.", days=-30)
        create_question(question_text="Future question.", days=30)
        response = self.client.get(reverse("core:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [question],
        )
    
    def test_two_past_questions(self):
        """
        A página inicial pode exibir múltiplas perguntas, ordenadas por pub_date.
        """
        question1 = create_question(question_text="Past question 1", days=-30)
        question2 = create_question(question_text="Past question 2", days=-5)
        response = self.client.get(reverse("core:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [question2, question1],
        )


# ----------------------------
# Testes da DetailView
# ----------------------------
class QuestionDetailViewTest(TestCase):

    def test_future_question(self):
        """
        A DetailView deve retornar 404 para perguntas com pub_date no futuro.
        """
        future_question = create_question(question_text="Future question.", days=5)
        url = reverse("core:detail", args=(future_question.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_past_question(self):
        """
        A DetailView deve exibir o texto da pergunta se ela estiver publicada.
        """
        past_question = create_question(question_text="Past Question.", days=-5)
        url = reverse("core:detail", args=(past_question.id,))
        response = self.client.get(url)
        self.assertContains(response, past_question.question_text)


# ----------------------------
# Testes do método __str__
# ----------------------------
class QuestionStrTests(TestCase):

    def test_str_returns_question_text(self):
        """
        O método __str__ deve retornar o texto da pergunta.
        """
        question = Question.objects.create(
            question_text="Hello World",
            pub_date=timezone.now()
        )
        self.assertEqual(str(question), "Hello World")


class ChoiceStrTests(TestCase):

    def test_str_returns_choice_text(self):
        """
        O método __str__ deve retornar o texto da escolha.
        """
        question = Question.objects.create(
            question_text="Pergunta",
            pub_date=timezone.now()
        )
        choice = question.choice_set.create(choice_text="Opção A")

        self.assertEqual(str(choice), "Opção A")


# ----------------------------
# Testes da view de voto
# ----------------------------
class VoteViewTests(TestCase):

    def setUp(self):
        # Cria e autentica um usuário para testar o fluxo de voto
        self.user = User.objects.create_user(
            username="testuser",
            password="123456"
        )
        self.client.login(username="testuser", password="123456")

    def test_vote_without_choice_shows_error(self):
        """
        Se o usuário enviar o formulário sem escolher uma opção,
        a view deve retornar erro e renderizar a página novamente.
        """
        question = create_question("Pergunta teste", 0)

        response = self.client.post(
            reverse("core:vote", args=(question.id,)),
            data={}  
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "select a choice")

    def test_vote_increments_choice_votes(self):
        """
        Votar em uma opção deve aumentar a contagem de votos daquela opção.
        """
        question = create_question("Pergunta teste", 0)
        choice = question.choice_set.create(choice_text="Opção A")

        self.client.post(
            reverse("core:vote", args=(question.id,)),
            data={"choice": choice.id}
        )

        choice.refresh_from_db()
        self.assertEqual(choice.votes, 1)
