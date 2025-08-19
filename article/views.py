from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, View
from .models import Article, Category , Comment


class ArticleListView(ListView):
    template_name = 'article/article_list.html'
    queryset = Article.objects.filter(publish=True)
    paginate_by = 3
    context_object_name = 'article_list'


def article_detail(request,pk):
    detail = get_object_or_404(Article, pk=pk)

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        text = request.POST.get('text')
        Comment.objects.create(name=name, text=text,email=email )

    return render(request, 'article/article_detail.html', {'article_detail': detail})


class CategoryView(ListView):
    template_name = 'article/category.html'
    queryset = Category.objects.filter(publish=True)
    context_object_name = 'category'


