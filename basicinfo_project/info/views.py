from django.shortcuts import render, redirect

from .models import Basic_Info
from .forms import BasicInfoForm

# Create your views here.

def home(request):
    if request.method == "POST":
        form = BasicInfoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BasicInfoForm()

    infos = Basic_Info.objects.all()
    return render(request, "home.html", {"form": form, "infos": infos})
