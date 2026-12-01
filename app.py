from flask import Flask, jsonify, request, render_template
from pymongo import MongoClient
import json

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["todo_db"]
collection = db["todo_items"]

@app.route("/")
def home():
    return "Hello, Flask with Git!"

@app.route("/api")
def api():
    with open("data.json") as f:
        data = json.load(f)
    return jsonify(data)

@app.route("/todo")
def todo():
    return render_template("todo.html")

@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    data = request.get_json(silent=True) or request.form
    item_name = data.get("itemName")
    item_description = data.get("itemDescription")

    todo_item = {
        "itemName": item_name,
        "itemDescription": item_description
    }
    collection.insert_one(todo_item)

    return jsonify({"message": "To-Do item saved successfully!", "item": {
        "itemName": item_name,
        "itemDescription": item_description
    }}), 201

if __name__ == "__main__":
    app.run(debug=True)
