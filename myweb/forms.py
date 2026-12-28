from django import forms
from myweb.models import contact , Newsletter
from captcha.fields import CaptchaField



class NameForm(forms.Form):
    name=forms.CharField(max_length=255)
    email=forms.EmailField()
    subject=forms.CharField(max_length=255)
    massage=forms.CharField(widget=forms.Textarea)


class ContactForm(forms.ModelForm):
    captcha = CaptchaField()
    class Meta:
        model=contact
        fields= ['name', 'email', 'subject', 'massage']

class NewsletterForm(forms.ModelForm):

        class Meta:
            model=Newsletter
            fields= ['email']