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
- `accounts/` — User accounts application
- `templates/` — HTML templates
- `statics/` — CSS, JavaScript, fonts, and static images
- `media/` — Local media files

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies.
4. Configure environment variables.
5. Run database migrations.
6. Start the development server.

### Windows

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

```bat
venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Create your `.env` file by copying `.env.example`:

```bat
copy .env.example .env
```

Edit `.env` and replace the sample `SECRET_KEY` with your own secret key.

Run migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Development Status

This project is a work in progress. Features, tests, documentation, and configuration may change as development continues.

## License

License and attribution for third-party templates and assets are to be determined.
