from django.db import models


class Movie(models.Model):
    title = models.CharField(max_length=255)
    genre = models.CharField(max_length=100)
    duration_minutes = models.PositiveIntegerField()
    rating = models.FloatField()

    def __str__(self):
        return self.title
    
class Viewer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    is_subscribed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    viewer = models.ForeignKey(
        Viewer, 
        null=True,     
        blank=True,    
        on_delete=models.CASCADE
    ) 
    score = models.PositiveIntegerField()

    def __str__(self):

        viewer_name = f"by {self.viewer.first_name} {self.viewer.last_name}" if self.viewer else "by Anonymous"
        return f"Review of {self.movie.title} {viewer_name}"