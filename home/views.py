from django.shortcuts import render
from article.models import Article


def home(request):
    latest_news = Article.objects.latest_article()
    interesting_news = Article.objects.interesting()
    weekly = Article.objects.visited_week()
    suggestion = Article.objects.suggestion()
    return render(request, 'home/index.html',
                  {'last_news': latest_news, 'interesting_news': interesting_news, 'weekly': weekly,
                   'suggestion': suggestion})
