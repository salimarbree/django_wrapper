# ZGS Administration Backend

Django REST API for the ZGS website administration.

- Django 6.1, Django REST Framework 3.18, PostgreSQL
- JWT login with SimpleJWT
- Custom User model with roles (`viewer`, `editor`, `admin`)
- One Django app per model
- Shared base classes for responses, errors, filters, serializers and viewsets
- Public read-only API and private role-protected API

## Requirements

- Python 3.12+
- PostgreSQL
- Packages in `requirements.txt`

## Project Structure

```
django_wrapper/        Main project package (settings, urls, base classes)
authentication/        Login, register, refresh, logout, profile, password, roles
user/                  Custom User model and admin user management API
menuItem/              NavigationItem
websitePage/           WebsitePage
pageSection/           PageSection
service/               Service
product/               Product
browserPlan/           BrowserPlan
appDownload/           AppDownload
mediaItem/             MediaItem
portfolioProject/      PortfolioProject
event/                 Event
tutorial/              Tutorial
faq/                   FAQ
office/                Office
technology/            Technology
integration/           Integration
siteSetting/           SiteSetting
```

Each model app has `models.py`, `serializers.py`, `views.py`, `urls.py`, `admin.py` and migrations.

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Create the database (example)
createdb django_wrapper

cp .env.example .env
# Edit .env for your local database and settings

python3 manage.py migrate
python3 manage.py seed_demo
python3 manage.py createsuperuser
python3 manage.py runserver
```

The API starts at `http://127.0.0.1:8000/api/`.
Django admin is at `http://127.0.0.1:8000/admin/`.

## Roles

| Role   | Access |
|--------|--------|
| viewer | List and view content |
| editor | List, view, create, update and delete content |
| admin  | All content actions and user management |

Roles are Django groups. The `authentication` migration creates them. You can run:
```bash
python3 manage.py setup_roles
```
to create or update the role groups and their permissions.

The first admin is created with `python3 manage.py createsuperuser`.
New users from `/api/auth/register/` get the `viewer` role.

## Authentication

Header: `Authorization: Bearer <access>`

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register/` | Register a viewer account |
| POST | `/api/auth/login/` | Login and get access and refresh tokens |
| POST | `/api/auth/token/refresh/` | Get a new access token |
| POST | `/api/auth/logout/` | Blacklist a refresh token |
| GET, PATCH | `/api/auth/me/` | View or update own profile |
| POST | `/api/auth/change-password/` | Change own password and log out all sessions |
| GET, POST, PATCH, DELETE | `/api/users/` | Admin user management |

`DELETE /api/users/<id>/` deactivates the account. It does not remove the row.

Token lifetimes: access 15 minutes, refresh 7 days. Change them with
`JWT_ACCESS_MINUTES` and `JWT_REFRESH_DAYS`.

Registration is on in DEBUG mode and off in production by default.
Control it with `ALLOW_REGISTRATION`.

## Response Format

Every success and error response has the same shape:

```json
{
  "status": "success",
  "message": "Record created successfully.",
  "data": {},
  "pagination": null
}
```

- `status` is `"success"` or `"error"`.
- `message` is a plain text message.
- `data` holds the record, list, field errors or `null`.
- `pagination` holds page data on lists, otherwise `null`.

In viewsets, return only the message:
```python
return self.success("Record created successfully.", data=serializer.data)
```
The status code is set by action: `create` gives 201, other actions give 200.
For plain API views use `success_response("Saved.", data=...)`.

Errors are handled globally:
- Validation errors return 400 with field errors in `data`.
- PostgreSQL errors return 400, 409 or 503 with a readable message.
- 401, 403, 404, 405 and 500 also use the same error envelope.
- When `DEBUG=False`, users never see tracebacks. Details go to the server log.

## Serializers

`MetaFieldsSerializer` adds all model fields and audit fields automatically.
Audit fields are `id`, `created_at`, `updated_at` and `created_by`. They are read-only.

Leave `fields = []` for automatic fields:
```python
class EventSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = Event
        fields = []
```

Use a custom list to select fields:
```python
class EventSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = Event
        fields = ["title", "slug"]
```

Declared custom fields work too. Validation errors are wrapped by
`ValidationMixin`. Django `ValidationError` and `ValueError` in `validate()`
or `validate_<field>()` become normal 400 error responses.

## Filters and Pagination

Every list endpoint uses `GlobalFilterBackend`:

| Parameter | Example | Purpose |
|-----------|---------|---------|
| `search` or `q` | `?search=proxy` | Search text fields |
| field name | `?is_visible=true` | Exact match |
| `__in` | `?category=a,b` | Match any value |
| `__icontains` | `?title__icontains=web` | Text contains |
| `ordering` | `?ordering=title` or `?ordering=-created_at` | Sort fields |
| `page` | `?page=2` | Page number |
| `page_size` | `?page_size=20` | Items per page (default 10, max 100) |

Lists show the newest records first (`-created_at`) by default.
Unknown query parameters are ignored. Invalid filter values return 400.

## API Endpoints

Private routes need a token and role permission.

| Resource | Private route | Public route |
|----------|---------------|--------------|
| Pages | `/api/pages/` | `/api/public/pages/` |
| Sections | `/api/sections/` | `/api/public/sections/` |
| Menu items | `/api/menu-items/` | `/api/public/menu-items/` |
| Services | `/api/services/` | `/api/public/services/` |
| Products | `/api/products/` | `/api/public/products/` |
| Browser plans | `/api/browser-plans/` | `/api/public/browser-plans/` |
| App downloads | `/api/app-downloads/` | `/api/public/app-downloads/` |
| Media | `/api/media/` | `/api/public/media/` |
| Portfolio | `/api/portfolio/` | `/api/public/portfolio/` |
| Events | `/api/events/` | `/api/public/events/` |
| Tutorials | `/api/tutorials/` | `/api/public/tutorials/` |
| FAQs | `/api/faqs/` | `/api/public/faqs/` |
| Offices | `/api/offices/` | `/api/public/offices/` |
| Technologies | `/api/technologies/` | `/api/public/technologies/` |
| Integrations | `/api/integrations/` | `/api/public/integrations/` |
| Site settings | `/api/settings/` | Not public |

Public routes are read-only. Records with `is_visible=False` are hidden from
public lists and public detail URLs.

## Base Classes

All base code is in `django_wrapper/`:

- `metafields.py`: `MetaFields` abstract model (UUID id, timestamps, creator).
- `viewsets.py`: `BaseModelViewSet`, `PrivateModelViewSet`, `PublicModelViewSet`.
- `serializers.py`: `MetaFieldsSerializer`, `ValidationMixin`, `wrap_validation`.
- `responses.py`: `success_response`, `error_response`, `build_response`.
- `exceptions.py`: global DRF exception handler and PostgreSQL error messages.
- `filters.py`: `GlobalFilterBackend`.
- `pagination.py`: `StandardPagination`.
- `middleware.py`: catches errors outside DRF views.
- `views.py`: JSON handlers for 400, 403, 404 and 500.

A content viewset only sets its queryset and serializer:
```python
class EventViewSet(PrivateModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
```

## Production Checklist

Set these environment variables (see `.env.example`):

- `DEBUG=False`
- `SECRET_KEY`: long random value. Required when `DEBUG=False`.
- `ALLOWED_HOSTS`: your real domain names.
- `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`
- `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, `DEFAULT_FROM_EMAIL`
- `CACHE_BACKEND` and `CACHE_LOCATION`: use a shared cache such as Redis when you run more than one worker.
- `USE_X_FORWARDED_PROTO=True` behind a proxy that sets `X-Forwarded-Proto`.
- `LOG_LEVEL=INFO`

Run before start:
```bash
python3 manage.py check --deploy
python3 manage.py migrate
python3 manage.py collectstatic --noinput
```

Other live notes:
- HTTPS flags are on when `DEBUG=False`: SSL redirect, secure cookies, HSTS, no-sniff and frame deny.
- Use a WSGI server such as Gunicorn behind Nginx. Do not use `runserver`.
- Throttling uses Django cache. Local memory cache does not share limits between workers.
- A separate frontend domain needs CORS setup. It is not enabled now.
- Take regular PostgreSQL backups.

## Management Commands

```bash
python3 manage.py seed_demo        # Add demo website content (safe to run again)
python3 manage.py setup_roles      # Create or update role groups and permissions
```
