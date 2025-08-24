from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# ----------------- DATABASE SETUP -----------------
def init_db():
    conn = sqlite3.connect("tuition.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            student_class TEXT,
            school TEXT,
            address TEXT,
            phone TEXT,
            fees TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()


# ----------------- ROUTES -----------------
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        student_class = request.form['student_class']
        school = request.form['school']
        address = request.form['address']
        phone = request.form['phone']
        fees = request.form['fees']

        conn = sqlite3.connect("tuition.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO students (name, student_class, school, address, phone, fees) VALUES (?, ?, ?, ?, ?, ?)",
                    (name, student_class, school, address, phone, fees))
        conn.commit()
        conn.close()

        return redirect('/students')

    return render_template('student_form.html')


@app.route('/students')
def students():
    conn = sqlite3.connect("tuition.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    data = cur.fetchall()
    conn.close()
    return render_template('students.html', students=data)


# ----------------- DELETE STUDENT -----------------
@app.route('/delete/<int:student_id>')
def delete(student_id):
    conn = sqlite3.connect("tuition.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('students'))


if __name__ == '__main__':
    app.run(debug=True)
