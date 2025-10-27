from django.db import models
from movies.models import Movies
from django.core.validators import MinValueValidator, MaxValueValidator

class Review(models.Model):
    movie = models.ForeignKey(Movies, on_delete=models.PROTECT, related_name='reviews')
    stars = models.IntegerField(
        validators=[
            MinValueValidator(0, 'Avaliação não pode ser inferior a zero estrelas.'),
            MaxValueValidator(5, 'Avaliação não pode ser superior a cinco estrelas.')
        ]
    )
    comment = models.TextField(null=True, blank=True)

    # def __str__(self):
    #     return self.movie