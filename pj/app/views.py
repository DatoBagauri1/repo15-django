from django.shortcuts import render
from .models import Movie, Viewer, Review



def movie_list(request):
    exact_movie = Movie.objects.filter(title__exact="Inception")
    lastname_contains = Viewer.objects.filter(last_name__contains="Smith")
    genre_starts = Movie.objects.filter(genre__startswith="Action")
    email_ends = Viewer.objects.filter(email__endswith="@gmail.com")
    long_movies= Movie.objects.filter(duration_minutes__gt=120)
    high_score_reviews= Review.objects.filter(score__gte=8)
    low_rating_movies= Movie.objects.filter(rating__lt=5.0)
    young_viewers= Viewer.objects.filter(age__lte=18)
    medium_length_movies= Movie.objects.filter(duration_minutes__range=(90, 150))
    movies_in_list_by_id=Movie.objects.filter(id__in=[1, 2, 3, 4, 5])
    reviews_without_viewer= Review.objects.filter(viewer__isnull=True)
    return render(request, 'movie_list.html', {'movie_exact': exact_movie, 'viewers_contains_lastname': lastname_contains, 'genre_starts': genre_starts, 'email_ends': email_ends, 'long_movies': long_movies
                                               , 'high_score_reviews': high_score_reviews, 'low_rating_movies': low_rating_movies, 'young_viewers': young_viewers, 'medium_length_movies': medium_length_movies,
                                                 'movies_in_list_by_id': movies_in_list_by_id, 'reviews_without_viewer': reviews_without_viewer})