from register import app, db

# Drop all tables and recreate them
with app.app_context():
    db.drop_all()
    db.create_all()
    print("Database tables recreated successfully!")
