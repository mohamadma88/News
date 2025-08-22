from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model
from django_jalali.db import models as jmodels
from .managers import News


class Category(models.Model):
    title = models.CharField(max_length=50, unique=True, verbose_name='عنوان')
    image = models.ImageField(upload_to='category', null=True, blank=True, verbose_name='عکس')
    is_publish = models.BooleanField(default=True, verbose_name='منتشر شود؟')
    # slug = models.SlugField(max_length=50, unique=True)
    created_at = jmodels.jDateTimeField(auto_now_add=True)
    updated_at = jmodels.jDateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Tag(models.Model):
    title = models.CharField(max_length=50, unique=True, verbose_name='تگ')
    created_at = jmodels.jDateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Article(models.Model):
    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, verbose_name='نویسنده')
    category = models.ManyToManyField(Category, verbose_name='کتگوری')
    title = models.CharField(max_length=150, unique=True, verbose_name='عنوان')
    slug = models.SlugField(max_length=150, unique=True, verbose_name='سلاگ')
    description = models.TextField(verbose_name='متن')
    tags = models.ManyToManyField(Tag, blank=True, related_name='articles', verbose_name='تگ')
    views = models.PositiveIntegerField(default=0, verbose_name='بازدید')
    image1 = models.ImageField(upload_to='news', null=True, blank=True, verbose_name='عکس اول')
    image2 = models.ImageField(upload_to='news', null=True, blank=True, verbose_name='عکس دوم')
    is_publish = models.BooleanField(default=True, verbose_name='منتشر شود؟')
    is_interesting = models.BooleanField(verbose_name='خبر جالب')
    is_special = models.BooleanField(verbose_name='خبر ویژه')
    is_suggestion = models.BooleanField(verbose_name='پیشنهاد ما',blank=True,null=True)
    created_at = jmodels.jDateTimeField(auto_now_add=True)
    updated_at = jmodels.jDateTimeField(auto_now=True)
    objects = News.as_manager()

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('news:article_detail', args=[self.slug])


class ArticleViews(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='article')
    last_viewed = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('article', 'user')


class Comment(models.Model):
    name = models.CharField(max_length=50, verbose_name='نام')
    email = models.EmailField(verbose_name='ایمیل')
    text = models.TextField(verbose_name='متن')
    created_at = jmodels.jDateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
