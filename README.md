# Django Blog & Personal Website

A personal website and blog built with Python and Django. This project is currently under development.

## Features

### Personal Website
- Home page
- About page
- Contact form

### Blog
- Blog post listing and detail pages
- Categories
- Author-based filtering
- Search functionality
- Pagination
- Custom Django template tags
- Previous and next post navigation

## Tech Stack

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript
- Bootstrap

## Project Structure

- `config/` — Django project settings and URL configuration
- `blog/` — Blog application
- `myweb/` — Personal website application
- `templates/` — HTML templates
- `statics/` — CSS, JavaScript, fonts, and static images
- `media/` — Local media files

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies from `requirements.txt`.
4. Configure the `DJANGO_SECRET_KEY` environment variable.
5. Run database migrations.
6. Start the development server.

```bash
python -m venv venv
```

On Windows:

```bat
venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Development Status

This project is a work in progress. Features, tests, documentation, and configuration may change as development continues.

## License

License and attribution for third-party templates and assets are to be determined.
