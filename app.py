
from flask import Flask, request, jsonify
from services import get_all_students, create_student
from constants import INVALID_INPUT_MESSAGE

app = Flask(__name__)


@app.route('/students', methods=['GET'])
def get_students():
    """Return all students."""
    return jsonify(get_all_students()), 200


@app.route('/students', methods=['POST'])
def add_student():
    """Add a new student."""
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": INVALID_INPUT_MESSAGE}), 400

    if 'name' not in data or 'mark' not in data:
        return jsonify({"error": INVALID_INPUT_MESSAGE}), 400

    try:
        student = create_student(data['name'], data['mark'])
        return jsonify(student), 201
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


if __name__ == '__main__':
    app.run(debug=True)
