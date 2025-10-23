from django.db import models

# Create your models here.
class Review(models.Model) :
    user_name = models.CharField(max_length=255)
    review_text = models.TextField(max_length=2000)  # entrega un bloque de texto
    rating = models.IntegerField()     # calificación numérica

    def __str__(self):
        return f"{self.user_name} - {self.rating} - PK:{self.pk}" # representación legible del objeto