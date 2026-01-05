from fastapi import FastAPI, Request, Form
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
import database

app = FastAPI(title="Patient Zeroverse")
templates = Jinja2Templates(directory="templates")

database.init_db()

# ---------------- HOME ----------------
@app.get("/")
def home(request: Request):
    conn = database.get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT p.id, p.name, p.age,
               d.name AS doctor,
               dis.name AS disease
        FROM patients p
        LEFT JOIN doctors d ON p.doctor_id = d.id
        LEFT JOIN diseases dis ON p.disease_id = dis.id
    """)
    patients = cursor.fetchall()

    cursor.execute("SELECT id, name FROM doctors")
    doctors = cursor.fetchall()

    cursor.execute("SELECT id, name FROM diseases")
    diseases = cursor.fetchall()

    conn.close()

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "patients": patients,
            "doctors": doctors,
            "diseases": diseases
        }
    )

# ---------------- PAZIENTI ----------------
@app.post("/add")
def add_patient(
    name: str = Form(...),
    age: int = Form(...),
    doctor_id: int = Form(...),
    disease_id: int = Form(...)
):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO patients (name, age, doctor_id, disease_id) VALUES (?, ?, ?, ?)",
        (name, age, doctor_id, disease_id)
    )
    conn.commit()
    conn.close()
    return JSONResponse({"success": True})

@app.post("/update/{patient_id}")
def update_patient(
    patient_id: int,
    name: str = Form(...),
    age: int = Form(...),
    doctor_id: int = Form(...),
    disease_id: int = Form(...)
):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE patients
        SET name=?, age=?, doctor_id=?, disease_id=?
        WHERE id=?
    """, (name, age, doctor_id, disease_id, patient_id))
    conn.commit()
    conn.close()
    return JSONResponse({"success": True})

@app.post("/delete/{patient_id}")
def delete_patient(patient_id: int):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE id=?", (patient_id,))
    conn.commit()
    conn.close()
    return JSONResponse({"success": True})

# ---------------- DOTTORI ----------------
@app.post("/doctors/add")
def add_doctor(name: str = Form(...)):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO doctors (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()
    return JSONResponse({"success": True})

@app.post("/doctors/update/{doctor_id}")
def update_doctor(doctor_id: int, name: str = Form(...)):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE doctors SET name=? WHERE id=?", (name, doctor_id))
    conn.commit()
    conn.close()
    return JSONResponse({"success": True})

@app.post("/doctors/delete/{doctor_id}")
def delete_doctor(doctor_id: int):
    conn = database.get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM patients WHERE doctor_id=?",
        (doctor_id,)
    )
    if cursor.fetchone()[0] > 0:
        conn.close()
        return JSONResponse({"error": "doctor_in_use"}, status_code=400)

    cursor.execute("DELETE FROM doctors WHERE id=?", (doctor_id,))
    conn.commit()
    conn.close()
    return JSONResponse({"success": True})

# ---------------- MALATTIE (NUOVO) ----------------
@app.post("/diseases/add")
def add_disease(name: str = Form(...)):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO diseases (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()
    return JSONResponse({"success": True})

@app.post("/diseases/update/{disease_id}")
def update_disease(disease_id: int, name: str = Form(...)):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE diseases SET name=? WHERE id=?",
        (name, disease_id)
    )
    conn.commit()
    conn.close()
    return JSONResponse({"success": True})

@app.post("/diseases/delete/{disease_id}")
def delete_disease(disease_id: int):
    conn = database.get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM patients WHERE disease_id=?",
        (disease_id,)
    )
    if cursor.fetchone()[0] > 0:
        conn.close()
        return JSONResponse({"error": "disease_in_use"}, status_code=400)

    cursor.execute("DELETE FROM diseases WHERE id=?", (disease_id,))
    conn.commit()
    conn.close()
    return JSONResponse({"success": True})
