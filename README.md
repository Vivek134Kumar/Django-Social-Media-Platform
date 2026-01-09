# Social Platform

A modern, full-stack social media application built with Django, Django Channels, and Bootstrap.

## Features

- **User System**: Signup, Login (JWT & Session), Profile Management.
- **Social Graph**: Friend Requests (Accept/Reject), Followers, Real-time status.
- **Content**: Create Posts (Text + Image), Comments, Likes.
- **Real-Time Chat**: Instant 1-on-1 messaging using WebSockets.
- **Notifications**: Real-time alerts for likes, comments, and friend requests.
- **REST API**: Fully documented API endpoints secured with JWT.

## Tech Stack

- **Backend**: Django 4.2
- **Real-Time**: Django Channels, Redis
- **Database**: PostgreSQL (Production) / SQLite (Dev)
- **Frontend**: Bootstrap 5, Custom CSS, Vanilla JS
- **API**: Django REST Framework, SimpleJWT

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd social_platform
   ```

2. **Create Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**
   Create a `.env` file in the root directory:
   ```env
   SECRET_KEY=your_secret_key
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   DATABASE_URL=sqlite:///db.sqlite3
   REDIS_URL=redis://localhost:6379/0
   ```

5. **Migrations**
   ```bash
   python manage.py migrate
   ```

6. **Run Server**
   ```bash
   python manage.py runserver
   ```
   For real-time features, ensure Redis is running.

## API Documentation

The REST API is available at `/api/`.

**Auth**
- `POST /api/token/`: Get Access & Refresh Token.
- `POST /api/token/refresh/`: Refresh Access Token.

**Endpoints**
- `GET /api/posts/`: List all posts.
- `POST /api/posts/`: Create a post.
- `GET /api/users/`: List users.

## Deployment

This project is configured for deployment on platforms like Heroku/Render using `daphne` as the ASGI server.
- **Procfile** included.
- **WhiteNoise** configured for static files.

---
Developed by [Your Name]
