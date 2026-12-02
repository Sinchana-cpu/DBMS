from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Adven&456",
    database="crime_record_db"
)

# HOME

@app.route('/')
def home():
    cur = conn.cursor()
    cur.execute("SELECT * FROM investigation")
    
    investigations = cur.fetchall()

    

    cur.execute("SELECT * FROM fir")
    firs = cur.fetchall()

    cur.execute("SELECT * FROM accused")
    accuseds = cur.fetchall()

    return render_template(
    "index.html",
    firs=firs,
    accuseds=accuseds,
    investigations=investigations
)
@app.route('/add_investigation', methods=['POST'])
def add_investigation():

    fir_id = request.form['fir_id']
    officer = request.form['officer']
    remarks = request.form['remarks']
    action = request.form['action']
    date = request.form['date']

    cur = conn.cursor()

    cur.execute(
        "SELECT fir_id FROM fir WHERE fir_id=%s",
        (fir_id,)
    )

    if cur.fetchone() is None:
        return "Invalid FIR ID"

    cur.execute("""
    INSERT INTO investigation
    (
        fir_id,
        officer_name,
        remarks,
        next_action,
        investigation_date
    )
    VALUES(%s,%s,%s,%s,%s)
    """,
    (
        fir_id,
        officer,
        remarks,
        action,
        date
    ))

    conn.commit()

    return redirect('/')
@app.route('/update_investigation/<int:id>', methods=['POST'])
def update_investigation(id):

    remarks = request.form['remarks']

    cur = conn.cursor()

    cur.execute("""
    UPDATE investigation
    SET remarks=%s
    WHERE investigation_id=%s
    """,
    (
        remarks,
        id
    ))

    conn.commit()

    return redirect('/')
@app.route('/delete_investigation/<int:id>')
def delete_investigation(id):

    cur = conn.cursor()

    cur.execute(
        "DELETE FROM investigation WHERE investigation_id=%s",
        (id,)
    )

    conn.commit()

    return redirect('/')
# -----------------
# FIR CRUD
# -----------------

@app.route('/add_fir', methods=['POST'])
def add_fir():

    crime_type = request.form['crime_type']
    location = request.form['location']
    filing_date = request.form['filing_date']
    status = request.form['status']

    cur = conn.cursor()

    cur.execute("""
    INSERT INTO fir
    (
        crime_type,
        incident_location,
        filing_date,
        status
    )
    VALUES(%s,%s,%s,%s)
    """,
    (
        crime_type,
        location,
        filing_date,
        status
    ))

    conn.commit()

    return redirect('/')

@app.route('/update_fir/<int:id>', methods=['POST'])
def update_fir(id):

    status = request.form['status']

    cur = conn.cursor()

    cur.execute("""
    UPDATE fir
    SET status=%s
    WHERE fir_id=%s
    """, (status, id))

    conn.commit()

    return redirect('/')

@app.route('/delete_fir/<int:id>')
def delete_fir(id):

    cur = conn.cursor()

    cur.execute(
        "DELETE FROM fir WHERE fir_id=%s",
        (id,)
    )

    conn.commit()

    return redirect('/')

# -----------------
# ACCUSED CRUD
# -----------------

@app.route('/add_accused', methods=['POST'])
def add_accused():

    fir_id = request.form['fir_id']
    name = request.form['name']
    address = request.form['address']
    arrest = request.form['arrest']

    cur = conn.cursor()

    cur.execute(
        "SELECT fir_id FROM fir WHERE fir_id=%s",
        (fir_id,)
    )

    if cur.fetchone() is None:
        return "Invalid FIR ID"

    cur.execute("""
    INSERT INTO accused
    (
        fir_id,
        accused_name,
        address,
        arrest_status
    )
    VALUES(%s,%s,%s,%s)
    """,
    (
        fir_id,
        name,
        address,
        arrest
    ))

    conn.commit()

    return redirect('/')

@app.route('/update_accused/<int:id>', methods=['POST'])
def update_accused(id):

    arrest = request.form['arrest']

    cur = conn.cursor()

    cur.execute("""
    UPDATE accused
    SET arrest_status=%s
    WHERE accused_id=%s
    """,
    (
        arrest,
        id
    ))

    conn.commit()

    return redirect('/')

@app.route('/delete_accused/<int:id>')
def delete_accused(id):

    cur = conn.cursor()

    cur.execute(
        "DELETE FROM accused WHERE accused_id=%s",
        (id,)
    )

    conn.commit()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)