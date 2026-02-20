from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.db.models import Avg
from .models import Movie, Comment

class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

class MovieListView(ListView):
    model = Movie
    template_name = 'movies/movie_list.html'
    context_object_name = 'movies'

    def get_queryset(self):
        qs = Movie.objects.all().order_by('-rating')
        q = self.request.GET.get('q')
        genre = self.request.GET.get('genre')
        if q:
            qs = qs.filter(title__icontains=q)
        if genre:
            qs = qs.filter(genre__name=genre)
        return qs

class MovieDetailView(DetailView):
    model = Movie
    template_name = 'movies/movie_detail.html'

class MovieCreateView(CreateView):
    model = Movie
    fields = ['title', 'description', 'genre', 'release_date']
    template_name = 'movies/movie_form.html'
    success_url = reverse_lazy('movie_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class MovieUpdateView(UpdateView):
    model = Movie
    fields = ['title', 'description', 'genre', 'release_date']
    template_name = 'movies/movie_form.html'
    success_url = reverse_lazy('movie_list')

class MovieDeleteView(DeleteView):
    model = Movie
    template_name = 'movies/movie_confirm_delete.html'
    success_url = reverse_lazy('movie_list')

class CommentCreateView(CreateView):
    model = Comment
    fields = ['text']

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.movie_id = self.kwargs['pk']
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('movie_detail', kwargs={'pk': self.kwargs['pk']})