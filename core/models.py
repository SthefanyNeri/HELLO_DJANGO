import datetime
from django.db import models
from django.utils import timezone
from django.contrib import admin

class Question(models.Model):
    # Texto da pergunta
    question_text = models.CharField(max_length=200)

    # Data e hora em que foi publicada
    pub_date = models.DateTimeField("date published")

    # Indica no admin se a pergunta foi publicada nas últimas 24h
    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently",
    )
    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now

    def __str__(self):
        return self.question_text 


class Choice(models.Model):
    # Cada alternativa pertence a uma pergunta
    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    # Texto da opção de escolha
    choice_text = models.CharField(max_length=200)

    # Contador de votos
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text  # texto mostrado no admin e outros lugares
