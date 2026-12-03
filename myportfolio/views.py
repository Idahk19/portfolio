from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Project

def home(request):
    featured = Project.objects.filter(featured=True)[:3]
    return render(request, "myportfolio/home.html", {"projects": featured})

def projects(request):
    return render(request, "myportfolio/projects.html", {"projects": Project.objects.all()})

def project_detail(request, pk):
    return render(request, "myportfolio/project_detail.html", {"project": get_object_or_404(Project, pk=pk)})

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks for reaching out! I'll get back to you soon.")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "myportfolio/contact.html", {"form": form})