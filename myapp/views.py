from django.shortcuts import render
from .models import Job_details

def home(request):
    details = Job_details.objects.all()
    return render(request, "home.html", {"details": details})


def display(request, id):
    details = Job_details.objects.get(id=id)
    return render(request, "display.html", {"details": details})


def upload(request):
    if request.method == 'POST':
        image = request.FILES.get('images')

        Job_details.objects.create(
            images=image
        )

    details = Job_details.objects.all()
    return render(request, 'upload.html', {"details": details})