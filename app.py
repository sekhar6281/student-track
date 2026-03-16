from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

students = []

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)


@app.route("/students", methods=["POST"])
def add_student():

    data = request.json

    student = {
        "id": len(students) + 1,
        "name": data["name"],
        "attendance": "Absent"
    }

    students.append(student)

    return jsonify(student)


@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):

    global students
    students = [s for s in students if s["id"] != id]

    return jsonify({"message": "deleted"})


@app.route("/attendance/<int:id>", methods=["PUT"])
def mark_attendance(id):

    for s in students:
        if s["id"] == id:
            s["attendance"] = "Present"

    return jsonify({"message": "updated"})


if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(host="0.0.0.0", port=port)
