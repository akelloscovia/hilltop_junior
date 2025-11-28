from app import create_app
from app.extensions import db, migrate  # MUST import migrate here

app = create_app()

# This ensures Flask CLI sees `db` commands
migrate.init_app(app, db)

if __name__ == "__main__":
    app.run(debug=True)
