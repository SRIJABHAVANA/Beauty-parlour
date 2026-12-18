# Beauty Parlour Booking

A Django web application for browsing salon services and booking appointments.

## Requirements

- Python 3.10 or newer
- Django 5.2

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in your browser. The booking form lets customers
choose Facial, Hair Styling, Bridal Makeup, or Manicure.

## Configuration

For local development, the project uses a development-only secret key. Before
deploying, set these environment variables:

- `DJANGO_SECRET_KEY`: a unique, private Django secret key
- `DJANGO_DEBUG`: set to `False`
- `DJANGO_ALLOWED_HOSTS`: comma-separated host names for the deployment

The local SQLite database is intentionally excluded from Git. Run migrations
after deployment to create the database schema.

## Hosting

This is a Django application, not a Streamlit app. Streamlit Community Cloud
does not run Django projects directly; use a hosting service that supports
Django/WSGI or ASGI.
