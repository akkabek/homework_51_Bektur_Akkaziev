from django.shortcuts import render, redirect, get_object_or_404
from .models import Cat


def index(request):
    """Страница создания кота."""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        if name:
            cat = Cat.objects.create(name=name)
            return redirect('cat_detail', pk=cat.pk)
    return render(request, 'index.html')


def cat_detail(request, pk):
    """Информационная страница кота с формой взаимодействия."""
    cat = get_object_or_404(Cat, pk=pk)

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'feed':
            cat.feed()
        elif action == 'play':
            cat.play()
        elif action == 'sleep':
            cat.sleep()
        return redirect('cat_detail', pk=pk)

    return render(request, 'cat_detail.html', {'cat': cat})
