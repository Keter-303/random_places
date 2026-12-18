from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Place
from .forms import PlaceForm
import random

def home(request):
    return render(request, 'places/home.html')

@login_required
def places_list(request):
    places = Place.objects.filter(user=request.user)
    return render(request, 'places/places_list.html', {'places': places})

@login_required
def add_place(request):
    if request.method == 'POST':
        form = PlaceForm(request.POST)
        if form.is_valid():
            place = form.save(commit=False)
            place.user = request.user
            place.save()
            return redirect('places_list')
    else:
        form = PlaceForm()
    return render(request, 'places/add_place.html', {'form': form})

@login_required
def place_detail(request, place_id):
    place = get_object_or_404(Place, pk=place_id, user=request.user)
    return render(request, 'places/place_detail.html', {'place': place})

@login_required
def random_place(request):
    """A random place: one rated 10 comes up ten times as often as one rated 1."""
    places = list(Place.objects.filter(user=request.user))
    place = None
    if places:
        # Places saved before the 1-10 limit may hold 0 or less
        weights = [max(place.rating, 1) for place in places]
        place = random.choices(places, weights=weights)[0]
    return render(request, 'places/random_place.html', {'place': place})
