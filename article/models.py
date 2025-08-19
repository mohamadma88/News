from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model


class Category(models.Model):
    title = models.CharField(max_length=50, unique=True)
    image = models.ImageField(upload_to='category',null=True, blank=True)
    publish = models.BooleanField(default=True)
    # slug = models.SlugField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Tag(models.Model):
    title = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Article(models.Model):
    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=150, unique=True)
    slug = models.SlugField(max_length=150, unique=True)
    description = models.TextField()
    tags = models.ManyToManyField(Tag, blank=True, related_name='articles')
    views = models.IntegerField(default=0)
    image1 = models.ImageField(upload_to='news', null=True, blank=True)
    image2 = models.ImageField(upload_to='news', null=True, blank=True)
    publish = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('news:article_detail', args=[self.slug])


class Comment(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    text= models.TextField()

    def __str__(self):
        return self.name
