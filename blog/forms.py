from django import forms
from blog.models import Comment
from captcha.fields import CaptchaField
from django_summernote.forms import UploadForm
from django.core.validators import FileExtensionValidator
from .validators import (
    validate_image_size,
    validate_image_dimensions_post,
)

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

class CustomUploadForm(UploadForm):
    file = forms.ImageField(
        required=True,
        validators=[
            validate_image_size,
            validate_image_dimensions_post,
            FileExtensionValidator(
                allowed_extensions=['jpg', 'jpeg', 'png', 'webp']
            ),
        ]
    )

    def clean_file(self):
        file = self.cleaned_data['file']

        if file.image.format not in ('JPEG', 'PNG', 'WEBP'):
            raise forms.ValidationError("Invalid image format.")

        return file