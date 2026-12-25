from django.shortcuts import render ,redirect
from django.http import HttpResponse , HttpResponseRedirect
from myweb.models import contact
from myweb.forms import NameForm , ContactForm , NewsletterForm
from django.contrib import messages

def home(request):
    return render(request,"myweb/index.html")


def about(request):
    return render(request,"myweb/about.html")

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
           ticket = form.save(commit=False)   
           ticket.name = 'unknown'             
           ticket.save()                      
           messages.add_message(request, messages.SUCCESS, 'your ticket submited successfully')
           return redirect('myweb:contact')
        else:
            messages.add_message(request,messages.ERROR,"your ticket didn't submited")
    else:
        form = ContactForm()

    return render(request, 'myweb/contact.html', {'form': form})
def elements(request):
    return render(request,"myweb/elements.html")

def newsletter(request):
     if request.method == 'POST':
            form = NewsletterForm(request.POST)
    
            if form.is_valid():
                form.save()
                return HttpResponseRedirect('/')

            else:
                return HttpResponseRedirect('/')   
