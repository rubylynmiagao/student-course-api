from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)

# Allow requests for this classroom demonstration
CORS(app)
@app.route("/")
def home():
    return "Welcome to Student Course API! The server is running successfully."

# Fictional sample course data
courses = [
    {
        "id": 1,
        "code": "ITAS 3228",
        "name": "Web and Mobile Development",
        "description": "Introduction to web and mobile applications."
    },

    {
        "id": 2,
        "code": "IT 3120",
        "name": "System Integration and Architecture",
        "description": "Study of integrated information systems."
    },
    {
        "id": 3,
        "code": "IT 3110",
        "name": "Database Management",
        "description": "Introduction to database design and management."
    },
    {
        "id": 4,
        "code": "IT 3130",
        "name": "Networking",
        "description": "Fundamentals of computer networking."
    },
    {
        "id": 5,
        "code": "IT 3140",
        "name": "Information Assurance and Security",
        "description": "Introduction to information security."
    }
]


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "Student Course API is running!"
    }), 200


@app.route("/api/courses", methods=["GET"])
def get_courses():
    return jsonify(courses), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    for course in courses:
        if course["id"] == course_id:
            return jsonify(course), 200

    return jsonify({
        "error": "Course not found",
        "message": f"No course exists with ID {course_id}"
    }), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
