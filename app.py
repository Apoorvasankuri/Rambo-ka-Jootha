import os
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# 1. Setup the Flask App
app = Flask(__name__)

# 2. Setup the Database
# If running on Cloud (Render), use the cloud DB. If running locally, use deals.db.
database_url = os.environ.get('DATABASE_URL')
if database_url and database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

app.config['SQLALCHEMY_DATABASE_URI'] = database_url or 'sqlite:///' + os.path.join(basedir, 'deals.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
db = SQLAlchemy(app)

# 3. Define the Table Structure (The "Model")
class Deal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    acquirer = db.Column(db.String(100), nullable=False)
    target = db.Column(db.String(100), nullable=False)
    value = db.Column(db.String(50)) # e.g. "$50B"
    status = db.Column(db.String(50)) # e.g. "Confirmed", "Rumor"
    date = db.Column(db.String(50))   # e.g. "Oct 24, 2023"

# 4. The Route to display the data
@app.route('/')
def home():
    # Fetch ALL deals from the database
    all_deals = Deal.query.all()
    
    # Send them to the HTML
    return render_template('dashboard.html', deals=all_deals)

if __name__ == '__main__':
    # This creates the database file if it doesn't exist yet
    with app.app_context():
        db.create_all()
        
    app.run(debug=True)