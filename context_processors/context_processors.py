from article.models import Category


def recent_category(request):
    category = Category.objects.all()
    return {'category': category}
