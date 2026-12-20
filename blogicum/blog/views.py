from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from blog.constants import POSTS_ON_HOME_PAGE
from blog.models import Category, Post


def get_published_posts(queryset=Post.objects):
    """Возвращает queryset опубликованных постов с датой в прошлом.

    Начальный queryset можно передать аргументом,
    по умолчанию — все посты.
    """
    return queryset.select_related(
        'author', 'category', 'location'
    ).filter(
        is_published=True,
        pub_date__lte=timezone.now(),
    )


def index(request):
    """Главная страница: последние опубликованные посты."""
    recent_posts = (
        get_published_posts()
        .filter(category__is_published=True)
        .order_by('-pub_date')[:POSTS_ON_HOME_PAGE]
    )
    return render(request, 'blog/index.html', {
        'posts': recent_posts,
    })


def post_detail(request, post_id):
    """Страница отдельного поста."""
    post = get_object_or_404(
        get_published_posts(),
        pk=post_id,
        category__is_published=True,
    )
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    """Страница категории: все посты выбранной категории."""
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    posts = get_published_posts(category.posts.all()).order_by('-pub_date')
    return render(request, 'blog/category.html', {
        'category': category,
        'posts': posts,
    })
