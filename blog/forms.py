from django import forms
from blog.models import Comment
from captcha.fields import CaptchaField


class CommentForm(forms.ModelForm):
    
    class Meta:
        model=Comment
        fields=['name','email','subject','massage',]
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user and user.is_authenticated:
            self.fields['name'].initial = (
                user.first_name or user.username
            )
            self.fields['name'].disabled = True

            if user.email:
                self.fields['email'].initial = user.email
                self.fields['email'].disabled = True
