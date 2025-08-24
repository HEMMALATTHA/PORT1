from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .forms import ContactForm

def index(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()

            # Send email
            subject = "New Portfolio Contact"
            body = f"Name: {contact.name}\nEmail: {contact.email}\n\nMessage:\n{contact.message}"
            send_mail(subject, body, settings.EMAIL_HOST_USER, [settings.OWNER_EMAIL])

            messages.success(request, "Your message has been sent!")
            return redirect("index")
    else:
        form = ContactForm()
    return render(request, "portfolio/index.html", {"form": form})
