from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Place
from .forms import PlaceForm
import random

# Create your views here.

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
    places = Place.objects.filter(user=request.user)
    if not places:
        return render(request, 'places/random_place.html', {'place': None})

    weighted_places = []
    for place in places:
        weighted_places.extend([place] * place.rating)
    
    random_place = random.choice(weighted_places)
    return render(request, 'places/random_place.html', {'place': random_place})
