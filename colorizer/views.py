from django.shortcuts import render, redirect
from .forms import ImageUploadForm
from .models import ColorizedImage
from .utils import colorize_image
import os

def index(request):
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            colorized_img_obj = form.save()
            
            # Process the image
            input_path = colorized_img_obj.original_image.path
            output_relative_path = colorize_image(input_path)
            
            # Update the model with the processed image path
            colorized_img_obj.colorized_image = output_relative_path
            colorized_img_obj.save()
            
            return render(request, 'colorizer/result.html', {'image': colorized_img_obj})
    else:
        form = ImageUploadForm()
    
    return render(request, 'colorizer/index.html', {'form': form})
