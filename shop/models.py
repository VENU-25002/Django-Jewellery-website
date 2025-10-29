from django.db import models

# Create your models here.
class Jewellery(models.Model):
    CATEGORY_CHOICES = [
        ('Ring', 'Ring'),
        ('Necklace', 'Necklace'),
        ('Earring', 'Earring'),
        ('Bracelet', 'Bracelet'),
        ('Pendant', 'Pendant'),
    ]

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='jewellery_images/')

    def __str__(self):
        return self.name