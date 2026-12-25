from django.urls import path
from myweb import views

app_name='myweb'

urlpatterns = [
    path("", views.home, name='home'),
    path("about/", views.about,name='about'),
    path("contact/", views.contact, name='contact'),
    path("elements/",views.elements,name='elements'),
    path("newsletter/",views.newsletter,name='newsletter')
]
