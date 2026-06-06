from app import app
from db import init_db
from routes import register

register(app)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
