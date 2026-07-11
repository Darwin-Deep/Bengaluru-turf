from flask import Flask, render_template, redirect, url_for, request, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Booking
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SECRET_KEY'] = 'turf-secret-key-123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def get_available_slots():
    # Generate slots for today and tomorrow
    slots = []
    now = datetime.now()
    # Let's say slots are from 6 AM to 11 PM
    start_hour = 6
    end_hour = 23
    
    for day in range(2): # Today and Tomorrow
        date = now + timedelta(days=day)
        for hour in range(start_hour, end_hour + 1):
            slot_dt = datetime(date.year, date.month, date.day, hour, 0)
            status = 'available'
            if slot_dt < now:
                status = 'past'
            
            # Check if already booked
            slot_str = slot_dt.strftime("%Y-%m-%d %H:%M")
            existing_booking = Booking.query.filter_by(slot_time=slot_str).first()
            if existing_booking:
                status = 'booked'
                
            slots.append({
                'time': slot_str,
                'display': slot_dt.strftime("%d %b, %I:%M %p"),
                'status': status
            })
    return slots

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            if user.role == 'owner':
                return redirect(url_for('owner_dashboard'))
            return redirect(url_for('dashboard'))
        flash('Invalid email or password', 'error')
    return render_template('auth.html', mode='login')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        gender = request.form.get('gender')
        email = request.form.get('email')
        phone = request.form.get('phone')
        password = request.form.get('password')
        role = request.form.get('role', 'user') # Hidden field or dropdown

        user = User.query.filter_by(email=email).first()
        if user:
            flash('Email already exists', 'error')
            return redirect(url_for('register'))

        new_user = User(
            name=name,
            gender=gender,
            email=email,
            phone=phone,
            password=generate_password_hash(password, method='pbkdf2:sha256'),
            role=role
        )
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        return redirect(url_for('dashboard'))
    return render_template('auth.html', mode='register')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/book/<sport>', methods=['GET', 'POST'])
@login_required
def booking(sport):
    if request.method == 'POST':
        slot_time = request.form.get('slot_time')
        # Double check if still available
        existing = Booking.query.filter_by(slot_time=slot_time).first()
        if existing:
            flash('Slot already booked!', 'error')
            return redirect(url_for('booking', sport=sport))
            
        new_booking = Booking(user_id=current_user.id, sport=sport, slot_time=slot_time)
        db.session.add(new_booking)
        db.session.commit()
        flash('Booking successful!', 'success')
        return redirect(url_for('dashboard'))
        
    slots = get_available_slots()
    return render_template('booking.html', sport=sport, slots=slots)

@app.route('/dashboard')
@login_required
def dashboard():
    bookings = Booking.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', bookings=bookings)

@app.route('/owner/dashboard')
@login_required
def owner_dashboard():
    if current_user.role != 'owner':
        return redirect(url_for('dashboard'))
    all_bookings = Booking.query.all()
    return render_template('owner_dashboard.html', bookings=all_bookings)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
