from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

users = [
    {
        "email": "sundar@123",
        "password": "12345",
        "name": "Sundar"
    }
]

@app.route("/")
def home():
    return "Swiggy X Backend Running 🚀"

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    for user in users:
        if user["email"] == email and user["password"] == password:
            return jsonify({
                "message": "Login successful",
                "name": user["name"],
                "email": user["email"]
            })

    return jsonify({"message": "Invalid credentials"}), 401


@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    users.append({
        "name": data["name"],
        "email": data["email"],
        "password": data["password"]
    })

    return jsonify({"message": "Signup successful"})


if __name__ == "__main__":
    app.run(port=5001, debug=True)