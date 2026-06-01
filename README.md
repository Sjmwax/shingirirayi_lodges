# Shingirirayi Lodges & Dormitories (Django)

Simple Django project scaffold for the Shingirirayi Lodges & Dormitories company profile, branches, rooms and booking example.

Quick start

1. Create a virtualenv and activate it

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Run migrations and start server

```powershell
python manage.py migrate
python manage.py createsuperuser  # optional, for admin
python manage.py runserver
```

Project layout

- `manage.py` — Django CLI
- `shingirirayi_project/` — project settings and URLs
- `lodges/` — main app with models, views, templates
