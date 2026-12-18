from collections import Counter

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import PlaceForm
from .models import Place


class PlacesTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("owner", password="pass")
        self.other = User.objects.create_user("other", password="pass")
        self.client.force_login(self.user)

    def place(self, name, rating=5, user=None):
        return Place.objects.create(
            user=user or self.user, name=name, description="...", place_type="park", rating=rating
        )

    def test_pages_need_a_signed_in_user(self):
        self.client.logout()
        for name in ("places_list", "add_place", "random_place"):
            self.assertEqual(self.client.get(reverse(name)).status_code, 302, name)

    def test_a_user_sees_only_their_own_places(self):
        self.place("Mine")
        foreign = self.place("Foreign", user=self.other)
        self.assertContains(self.client.get(reverse("places_list")), "Mine")
        self.assertNotContains(self.client.get(reverse("places_list")), "Foreign")
        response = self.client.get(reverse("place_detail", args=[foreign.pk]))
        self.assertEqual(response.status_code, 404)

    def test_a_new_place_belongs_to_its_author(self):
        data = {"name": "Lake", "description": "...", "place_type": "nature", "rating": 9}
        self.assertRedirects(self.client.post(reverse("add_place"), data), reverse("places_list"))
        self.assertEqual(Place.objects.get(name="Lake").user, self.user)

    def test_rating_is_from_1_to_10(self):
        data = {"name": "Lake", "description": "...", "place_type": "nature"}
        for rating, valid in ((0, False), (1, True), (10, True), (11, False)):
            self.assertEqual(PlaceForm({**data, "rating": rating}).is_valid(), valid, rating)

    def test_random_place_without_places(self):
        self.assertIsNone(self.client.get(reverse("random_place")).context["place"])

    def test_random_place_survives_old_zero_ratings(self):
        self.place("Old", rating=0)
        self.assertEqual(self.client.get(reverse("random_place")).context["place"].name, "Old")

    def test_better_places_come_up_more_often(self):
        self.place("Best", rating=10)
        self.place("Worst", rating=1)
        seen = Counter(
            self.client.get(reverse("random_place")).context["place"].name for _ in range(200)
        )
        self.assertGreater(seen["Best"], seen["Worst"])
