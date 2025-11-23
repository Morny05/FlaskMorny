from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Test(db.Model):
    __tablename__ = 'test'  

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    company = db.Column(db.String(150))
    phone_number = db.Column(db.String(20))
    email = db.Column(db.String(150))
    created_at = db.Column(db.DateTime, server_default=db.func.now())
