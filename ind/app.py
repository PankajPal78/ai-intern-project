from flask import Flask, render_template, request
from pymongo import MongoClient
import json
import datetime

app = Flask(__name__)

# ----- MongoDB Connection -----
client = MongoClient("mongodb://localhost:27017/")  # Change if using Atlas
db = client["contact_database"]
collection = db["contact_messages"]

@app.route('/')
def home():
    return render_template('ind.html')   # Your contact page file

@app.route('/save', methods=['POST'])
def save_data():
    name = request.form['name']
    email = request.form['email']
    mobile = request.form['mobile']
    message = request.form['message']

    data = {
        "name": name,
        "email": email,
        "mobile": mobile,
        "message": message,
        "date": datetime.datetime.now()
    }

    # ----- Save to MongoDB -----
    collection.insert_one(data)

    # ----- Save to JSON File -----
    with open("data.json", "a") as f:
        f.write(json.dumps(data, default=str) + "\n")

    return "✅ Data Saved Successfully!"

if __name__ == "__main__":
    app.run(debug=True)
