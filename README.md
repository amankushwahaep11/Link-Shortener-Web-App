# 🔗 Link Shortener Web App

A Flask-based URL Shortener that generates unique short links, stores them in a JSON file, tracks click counts, and provides a dashboard to manage all shortened URLs.

## Features

- Generate unique 6-character short URLs
- Redirect users to the original URL
- Track click counts
- Dashboard showing all shortened links
- URL validation
- JSON-based storage
- REST API endpoint (`/api/links`)

## Technologies Used

- Python
- Flask
- HTML
- Jinja2
- JSON

## Installation

Clone the repository:

```bash
git clone <your-repository-link>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

## Routes

- `/`
- `/shorten`
- `/s/<code>`
- `/dashboard`
- `/api/links`


## Demo Screenshots

### Home Page

![Home Page](screenshots/homepage.png)

### Generated Short Link

![Shortened Link](screenshots/shortened_link.png)

### Dashboard

![Dashboard](screenshots/dashboard.png)

### API Endpoint

![API](screenshots/api_links.png)

