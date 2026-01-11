# Late Show API

This is a Flask API for managing episodes, guests, and appearances on the Late Show.

## Setup

1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Run migrations: `flask db upgrade`
6. Seed the database: `python seed.py`
7. Run the app: `python app.py`

## Models

- **Episode**: Has date and number.
- **Guest**: Has name and occupation.
- **Appearance**: Junction table with rating (1-5), belongs to Episode and Guest.

## Routes

- GET /episodes: List all episodes.
- GET /episodes/<id>: Get episode with appearances.
- GET /guests: List all guests.
- POST /appearances: Create a new appearance.

## Testing

Import the Postman collection `challenge-4-lateshow.postman_collection.json` to test the endpoints.
