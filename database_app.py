from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Interview(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    destination = db.Column(db.String(100), nullable=False)
    travel_type = db.Column(db.String(50), nullable=False)
    duration = db.Column(db.String(50), nullable=False)
    budget = db.Column(db.String(50), nullable=False)
    season = db.Column(db.String(50), nullable=False)
    activities = db.Column(db.Text, nullable=False)
    special_needs = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    recommendations = db.relationship('Recommendation', backref='interview', lazy=True)

class Recommendation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    interview_id = db.Column(db.Integer, db.ForeignKey('interview.id'), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    product = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    reason = db.Column(db.Text, nullable=False)
    priority = db.Column(db.Integer, default=1)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

def init_db(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()