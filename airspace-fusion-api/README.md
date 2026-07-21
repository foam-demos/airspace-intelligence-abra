# Airspace Fusion API

Django REST API that fuses FAA SWIM feeds, weather forecasts, and airspace constraints into a unified operational picture. Uses Celery for async data ingestion and Redis for caching. Run with `python manage.py runserver` after setting up PostgreSQL.