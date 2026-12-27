from django.shortcuts import render ,redirect
from django.http import HttpResponse , HttpResponseRedirect
from myweb.models import contact
from myweb.forms import NameForm , ContactForm , NewsletterForm
from django.contrib import messages
from django.views.decorators.http import require_POST, require_http_methods


def home(request):
    return render(request,"myweb/index.html")


def about(request):
    return render(request,"myweb/about.html")


@require_http_methods(["GET", "POST"])
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
           form.save()                         
           messages.add_message(request, messages.SUCCESS, 'your ticket submited successfully')
           return redirect('myweb:contact')
        else:
            messages.add_message(request,messages.ERROR,"your ticket didn't submited")
    else:
        form = ContactForm()

    return render(request, 'myweb/contact.html', {'form': form})
def elements(request):
    return render(request,"myweb/elements.html")

@require_POST
def newsletter(request):
    form = NewsletterForm(request.POST)

    if form.is_valid():
        form.save()
        messages.success(request, "Successfully subscribed.")
    else:
        messages.error(request, "Please enter a valid email address.")

    return redirect('myweb:home')