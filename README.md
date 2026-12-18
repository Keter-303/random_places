# Favorite Places

A small Django site: keep a list of places you like, rate them from 1 to 10 and let the site
pick where to go today. The better the rating, the more often a place comes up. Every user
sees only their own places. The interface is in Ukrainian.

A learning project; the tests and the fix for zero ratings were made with an AI assistant.

## Run

Python 3.10 or newer.

```bash
git clone https://github.com/Keter-303/random_places.git
cd random_places/django_project
python3 -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ and sign in. Tests: `python manage.py test`.
