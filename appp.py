from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB setup
client = MongoClient('mongodb://localhost:27017/')
db = client['booking']
time_collection = db['time']

# Home route to render booking page
@app.route('/')
def index():
    return render_template('book.html')

# Dashboard route (if needed)
@app.route('/dashboard')
def dashboard():
    return "Welcome to the Dashboard!"

# Route to handle slot booking
@app.route('/book_slot', methods=['POST'])
def book_slot():
    data = request.get_json()
    slot_time = data.get('time')

    # Check if the slot is already taken
    existing_slot = time_collection.find_one({'time': slot_time})

    if existing_slot:
        # Slot is already booked
        return jsonify({'success': False})
    else:
        # Slot is available, book it
        time_collection.insert_one({'time': slot_time})
        return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True)
