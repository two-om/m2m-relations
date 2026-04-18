from django.shortcuts import render
from .models import Article  # импорт модели

def articles_list(request):
    template = 'articles/news.html'
    ordering = '-published_at'

    articles = Article.objects.all().order_by(ordering)

    context = {'object_list': articles}

    return render(request, template, context)