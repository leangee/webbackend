from django.shortcuts import render
from django.shortcuts import HttpResponse
from .models import News,Category
from .forms import NewsForm
from django.shortcuts import redirect
from django.shortcuts import render, get_object_or_404

def index(request):
    news = News.objects.all()
    categories=Category.objects.all()
    context={
        'news': news,
        'title': 'Список новостей',
        'categories': categories,
    }
    return render(request, template_name='news/index.html',context=context)

def get_category(request,category_id):
    news=News.objects.filter(category_id=category_id)
    categories = Category.objects.all()
    category=Category.objects.get(pk=category_id)
    return render(request, 'news/category.html', {'news':news, 'categories':categories, 'category':category})

def get_category(request, pk):
    news = News.objects.filter(category_id=pk)
    categories = Category.objects.all()

    return render(request, 'news/index.html', {
        'news': news,
        'categories': categories,
        'title': 'Категория'
    })
    
def add_news(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NewsForm()

    return render(request, 'news/add_news.html', {'form': form})    

def view_news(request, news_id):
    news_item = get_object_or_404(News, pk=news_id)

    return render(request, 'news/view_news.html', {
        'news_item': news_item
    })