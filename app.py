
from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
import os

app = Flask(__name__)
CORS(app)


def get_db_connection():
    return psycopg2.connect(
        host="localhost",
        database="vitalweave_db",
        user="postgres",
        password=os.environ.get("VITALWEAVE_DB_PASSWORD"),
        port="5432"
    )


@app.route("/")
def home():
    return jsonify({
        "project": "VITALWEAVE",
        "status": "Backend running successfully"
    })


@app.route("/add_patient", methods=["POST"])
def add_patient():
    try:
        data = request.get_json()

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO patients
            (patient_name, age, gender, phone)
            VALUES (%s, %s, %s, %s)
            RETURNING patient_id
        """, (
            data["patient_name"],
            data["age"],
            data["gender"],
            data["phone"]
        ))

        patient_id = cur.fetchone()[0]

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({
            "message": "Patient added successfully",
            "patient_id": patient_id
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/patients")
def patients():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM patients")
        data = cur.fetchall()

        cur.close()
        conn.close()

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/add_vitals", methods=["POST"])
def add_vitals():
    try:
        data = request.get_json()

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO vital_readings
            (patient_id, systolic_bp, diastolic_bp,
             heart_rate, oxygen_level, body_temperature)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING reading_id
        """, (
            data["patient_id"],
            data["systolic_bp"],
            data["diastolic_bp"],
            data["heart_rate"],
            data["oxygen_level"],
            data["body_temperature"]
        ))

        reading_id = cur.fetchone()[0]

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({
            "message": "Vital readings saved successfully",
            "reading_id": reading_id
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/vitals")
def get_vitals():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT reading_id, patient_id, systolic_bp,
                   diastolic_bp, heart_rate, oxygen_level,
                   body_temperature, recorded_at
            FROM vital_readings
            ORDER BY recorded_at DESC
        """)

        data = cur.fetchall()

        cur.close()
        conn.close()

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/analyze_risk/<int:patient_id>", methods=["POST"])
def analyze_risk(patient_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT systolic_bp, diastolic_bp, heart_rate,
                   oxygen_level, body_temperature
            FROM vital_readings
            WHERE patient_id = %s
            ORDER BY recorded_at DESC
            LIMIT 1
        """, (patient_id,))

        reading = cur.fetchone()

        if reading is None:
            cur.close()
            conn.close()
            return jsonify({
                "error": "No vital readings found"
            }), 404

        systolic, diastolic, heart_rate, oxygen, temperature = reading

        score = 0
        reasons = []

        if systolic >= 140 or systolic < 90:
            score += 30
            reasons.append("Systolic BP outside demo limits")

        if diastolic >= 90 or diastolic < 60:
            score += 20
            reasons.append("Diastolic BP outside demo limits")

        if heart_rate >= 120 or heart_rate < 50:
            score += 20
            reasons.append("Heart rate outside demo limits")

        if oxygen < 94:
            score += 30
            reasons.append("Oxygen level below demo threshold")

        if temperature >= 38:
            score += 10
            reasons.append("Temperature above demo threshold")

        score = min(score, 100)

        if score >= 50:
            level = "High"
        elif score >= 20:
            level = "Moderate"
        else:
            level = "Low"

        reason = (
            ", ".join(reasons)
            if reasons
            else "No demo threshold alerts detected"
        )

        recommendation = {
            "High": "Review readings promptly and seek qualified clinical assessment.",
            "Moderate": "Review readings and consider qualified clinical assessment.",
            "Low": "Continue monitoring; this result does not rule out health concerns."
        }[level]

        cur.execute("""
            INSERT INTO risk_analysis
            (patient_id, risk_level, risk_score,
             risk_reason, recommendation)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING risk_id
        """, (patient_id, level, score, reason, recommendation))

        risk_id = cur.fetchone()[0]

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({
            "risk_id": risk_id,
            "patient_id": patient_id,
            "risk_level": level,
            "risk_score": score,
            "risk_reason": reason,
            "recommendation": recommendation
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print(app.url_map)
    app.run(debug=False, port=5000)
