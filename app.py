import os
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# --- Database Configuration ---
# Get the database URL from the environment (Render), or use local file if not found
database_url = os.environ.get('DATABASE_URL')

# Fix for some postgres URLs starting with 'postgres://' instead of 'postgresql://'
if database_url and database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

# Fallback to local sqlite if no cloud DB is found
app.config['SQLALCHEMY_DATABASE_URI'] = database_url or 'sqlite:///deals.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the Database
db = SQLAlchemy(app)

# --- Define the Table (Model) ---
class Deal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    acquirer = db.Column(db.String(100), nullable=False)
    target = db.Column(db.String(100), nullable=False)
    value = db.Column(db.String(50))
    status = db.Column(db.String(50))
    date = db.Column(db.String(50))

# --- Create Tables on Startup ---
# This ensures the tables exist in the Cloud DB when the app starts
with app.app_context():
    db.create_all()

# --- The Website Route ---
@app.route('/')
def home():
    try:
        deals = Deal.query.all()
        return render_template('dashboard.html', deals=deals)
    except Exception as e:
        return f"An error occurred: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)
