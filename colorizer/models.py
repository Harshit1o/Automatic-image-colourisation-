from django.db import models

class ColorizedImage(models.Model):
    original_image = models.ImageField(upload_to='uploads/')
    colorized_image = models.ImageField(upload_to='colorized/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image {self.id} uploaded at {self.created_at}"
