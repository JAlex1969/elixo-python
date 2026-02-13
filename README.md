# E-Lixo Zero Lisboa - Flask Application

A Flask-based web application for locating electronic waste recycling collection points in Lisbon, Portugal.

## Overview

This application helps citizens of Lisbon find the nearest collection points for recycling electronic and electrical equipment (WEEE). It features an interactive map, educational content, and user authentication.

## Features

- 🗺️ **Interactive Map**: Locate collection points using Leaflet maps
- 🔐 **User Authentication**: Register and login with encrypted passwords
- 📚 **Educational Content**: Learn about the importance of e-waste recycling
- 🗂️ **Classification Guide**: Understand what can be recycled and where
- 📧 **Contact Form**: Get in touch with questions or suggestions
- 📱 **Responsive Design**: Works on desktop, tablet, and mobile devices

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite
- **Frontend**: Jinja2 templates, vanilla JavaScript, CSS
- **Maps**: Leaflet.js
- **Security**: AES password encryption using cryptography library

## Project Structure

```
flask-app/
├── app.py                  # Main Flask application
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── database/
│   ├── schema.sql         # SQLite database schema
│   └── db.py              # Database utilities
├── routes/
│   ├── auth.py            # Authentication endpoints
│   ├── api.py             # API endpoints
│   └── pages.py           # Page rendering routes
├── utils/
│   └── auth.py            # Password encryption utilities
├── templates/
│   ├── base.html          # Base template
│   ├── index.html         # Home page
│   ├── auth.html          # Login/Register page
│   ├── mapa.html          # Interactive map
│   ├── educacao.html      # Education page
│   ├── classificacao.html # Classification guide
│   └── contato.html       # Contact page
└── static/
    ├── css/
    │   └── style.css      # Stylesheet
    └── js/
        └── main.js        # JavaScript utilities
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to the project directory**:
   ```bash
   cd c:\Users\Alex\.gemini\antigravity\playground\velvet-cosmos\flask-app
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Create environment file**:
   ```bash
   copy .env.example .env
   ```
   
   Edit `.env` and update the values as needed (optional for development).

6. **Run the application**:
   ```bash
   python app.py
   ```

7. **Open your browser**:
   Navigate to `http://localhost:5000`

## API Endpoints

### Authentication

- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user
- `GET /api/auth/me` - Get current user info

### Data

- `GET /api/points` - Get collection points (optional `?type=` filter)
- `GET /api/point-types` - Get all point types
- `POST /api/contact` - Submit contact form

### Pages

- `GET /` - Home page
- `GET /auth` - Authentication page
- `GET /mapa` - Interactive map
- `GET /educacao` - Education page
- `GET /classificacao` - Classification guide
- `GET /contato` - Contact page

## Database

The application uses SQLite with the following tables:

- **users**: User accounts with encrypted passwords
- **point_types**: Categories of collection points
- **collection_points**: Recycling collection locations

The database is automatically initialized on first run with sample data.

## Security

- Passwords are encrypted using AES-256 encryption
- Session-based authentication
- CSRF protection (built into Flask)
- Secure session cookies

## Development

To run in development mode with auto-reload:

```bash
python app.py
```

The application will run on `http://localhost:5000` with debug mode enabled.

## Production Deployment

For production deployment:

1. Set `FLASK_ENV=production` in `.env`
2. Change `FLASK_SECRET_KEY` to a strong random value
3. Change `ENCRYPTION_KEY` to a strong random value
4. Use a production WSGI server like Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

## Contributing

This project was created as a migration from a Next.js application to Flask. Contributions are welcome!

## License

This project is for educational purposes.

## Contact

For questions or support, use the contact form in the application or visit the Câmara Municipal de Lisboa website.
