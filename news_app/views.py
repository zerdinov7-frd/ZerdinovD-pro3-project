from django.shortcuts import render, get_object_or_404
from .models import Category, Post, ADV
from django.db.models import Q


def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all().order_by('-created_at')
    # Рандомные 4 рекламы
    advs = ADV.objects.order_by('?')[:4]
    context = {
        'hot_posts': hot_posts,
        'posts': posts,
        'advs': advs,
    }
    return render(request, "index.html", context)


def all_news_page(request):
    posts = Post.objects.all().order_by('-created_at')
    advs = ADV.objects.order_by('?')[:4]
    context = {
        'posts': posts,
        'advs': advs,
    }
    return render(request, "all-news.html", context)


def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    advs = ADV.objects.order_by('?')[:4]
    context = {
        'category': category,
        'posts': posts,
        'advs': advs,
    }
    return render(request, "news-by-category.html", context)


def search_page(request):
    advs = ADV.objects.order_by('?')[:4]
    return render(request, "search.html", {'advs': advs})


def search_results(request):
    query = request.GET.get('q')
    results = []
    advs = ADV.objects.order_by('?')[:4]
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    context = {
        'query': query,
        'results': results,
        'advs': advs,
    }
    return render(request, "search-results.html", context)


def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # Рандомные рекламы
    advs = ADV.objects.order_by('?')[:4]
    # 4 рандомных поста, исключая текущий, который мы читаем
    other_posts = Post.objects.exclude(pk=pk).order_by('?')[:4]

    context = {
        'post': post,
        'advs': advs,
        'other_posts': other_posts,
    }
    return render(request, "read-news.html", context)