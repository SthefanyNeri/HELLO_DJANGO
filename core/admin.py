from django.contrib import admin
from .models import Choice, Question

# Permite adicionar opções (Choices) diretamente dentro da pergunta no admin
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3  

# Personaliza a interface do admin para o modelo Question
class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text"]}),  
        ("Date information", {"fields": ["pub_date"]}),  
    ]
    inlines = [ChoiceInline]  
    list_display = ["question_text", "pub_date", "was_published_recently"]  
    list_filter = ["pub_date"]  
    search_fields = ["question_text"] 
    
# Registra o modelo com a configuração personalizada no admin
admin.site.register(Question, QuestionAdmin)
