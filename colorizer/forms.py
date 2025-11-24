from django import forms
from .models import ColorizedImage

class ImageUploadForm(forms.ModelForm):
    class Meta:
        model = ColorizedImage
        fields = ['original_image']
