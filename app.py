# MODULE 05 - STUDENT REST API
# Flask + SQLite + CRUD

from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# DATABASE SETUP
def init_db():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            marks INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# 1. GET ALL STUDENTS
@app.route('/students', methods=['GET'])
def get_students():
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

# 2. GET ONE STUDENT
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return jsonify(dict(row))
    return jsonify({"error": "Student Not Found"}), 404

# 3. CREATE STUDENT - POST
@app.route('/students', methods=['POST'])
def create_student():
    data = request.get_json()
    # Schema Validation
    if not data or 'name' not in data or 'course' not in data or 'marks' not in data:
        return jsonify({"error": "name, course, marks required"}), 400
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, course, marks) VALUES (?, ?, ?)",
                   (data['name'], data['course'], data['marks']))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return jsonify({"message": "Student Created", "id": new_id}), 201

# 4. UPDATE STUDENT - PUT
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.get_json()
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET name=?, course=?, marks=? WHERE id=?",
                   (data.get('name'), data.get('course'), data.get('marks'), id))
    conn.commit()
    conn.close()
    return jsonify({"message": "Student Updated"})

# 5. DELETE STUDENT
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Student Deleted"})

if __name__ == '__main__':
    app.run(debug=True)
