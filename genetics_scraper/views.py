from django.shortcuts import render, redirect
from .tasks import start_scraping_task
from .models import ClownfishProgeny

def index(request):
    progeny_list = ClownfishProgeny.objects.all()
    return render(request, 'genetics_scraper/index.html', {'progeny_list': progeny_list})

def trigger_scrape(request):
    if request.method == 'POST':
        target_url = request.POST.get('url')
        if target_url:
            start_scraping_task.delay(target_url) # .delay() sends the task to Celery
            return redirect('index') # Redirect back to the homepage
    return redirect('index')

