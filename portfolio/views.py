from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import Project


def home(request):
    """Public one-page portfolio. No login required."""
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Message saved — thank you. I will reply by email soon.",
            )
            return redirect("/#contact")
        messages.error(request, "Please fix the highlighted fields and try again.")
    else:
        form = ContactForm()

    projects = Project.objects.filter(is_published=True)
    return render(
        request,
        "portfolio/home.html",
        {"projects": projects, "form": form},
    )
