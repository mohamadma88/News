from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from django.views.generic import ListView, TemplateView
from jdatetime import timedelta

from .models import Article, Category, Comment
from django.db.models import F, Count


class ArticleListView(ListView):
    template_name = 'article/article_list.html'
    queryset = Article.objects.filter(is_publish=True)
    paginate_by = 3
    context_object_name = 'article_list'


def article_detail(request, pk):
    detail = get_object_or_404(Article, pk=pk)

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        text = request.POST.get('text')
        Comment.objects.create(name=name, text=text, email=email)

    session_key = f"viewed_news_{pk}"
    last_viewed = request.session.get(session_key)
    now = timezone.now().timestamp()

    if not last_viewed or now - last_viewed > 60 * 60 * 24:
        Article.objects.filter(pk=detail.pk).update(views=F("views") + 1)
        request.session[session_key] = now

    return render(request, 'article/article_detail.html', {'article_detail': detail})


class CategoryView(TemplateView):
    template_name = 'article/category.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = Category.objects.all()
        context['article'] = Article.objects.all()

        return context


def weekly_popular(request):
    one_week_ago = timezone.now() - timedelta(days=7)
    weekly_popular_article = Article.objects.filter(views_log__last_viewed__gte=one_week_ago).annotate(
        weekly_views=Count('views_log')).order_by('-weekly_views')[:10]

    return render(request, "article/weekly_popular.html", {"weekly_popular": weekly_popular_article})


