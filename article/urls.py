from django.urls import path
from . import views

app_name = 'news'
urlpatterns = [
    path('list/', views.ArticleListView.as_view(), name='list'),
    path('detail/<int:pk>', views.article_detail, name='detail'),
    path('categories/', views.CategoryView.as_view(), name='categories'),
    # path('weekly/', views.weekly_popular, name='weekly_popular'),

]
