import os
from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'arua_portal_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///arua_housing.db'
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Ensure the upload folder exists
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

db = SQLAlchemy(app)

# --- Database Models ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

class Property(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    type = db.Column(db.String(50), nullable=False)
    contact = db.Column(db.String(50), nullable=False)
    image_filename = db.Column(db.String(100), default='default.jpg')
    owner_id = db.Column(db.Integer, db.ForeignKey('user.id'))

# --- Routes ---
@app.route('/')
def index():
    properties = Property.query.all()
    # Simple Recommendation: Show properties of the same type as the last one uploaded
    recommendations = []
    if properties:
        latest_type = properties[-1].type
        recommendations = Property.query.filter_by(type=latest_type).limit(3).all()
    return render_template('index.html', properties=properties, recs=recommendations)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        hashed_pw = generate_password_hash(request.form['password'], method='pbkdf2:sha256')
        new_user = User(username=request.form['username'], password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('login.html', mode='Register')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and check_password_hash(user.password, request.form['password']):
            session['user_id'] = user.id
            session['username'] = user.username
            return redirect(url_for('index'))
    return render_template('login.html', mode='Login')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if 'user_id' not in session: return redirect(url_for('login'))
    if request.method == 'POST':
        # Handle Image Upload
        file = request.files.get('image')
        filename = 'default.jpg'
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        new_prop = Property(
            title=request.form['title'],
            location=request.form['location'],
            price=request.form['price'],
            type=request.form['type'],
            contact=request.form['contact'],
            image_filename=filename,
            owner_id=session['user_id']
        )
        db.session.add(new_prop)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('upload.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.drop_all() # Resetting database to apply new schema changes
        db.create_all()
    app.run(debug=True)