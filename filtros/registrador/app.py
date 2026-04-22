import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))

from flask import Flask, request, jsonify
from db.db import obtener_conexion

app = Flask(__name__)

@app.route("/filtros/registrar", methods = ["POST"])
def registrar():
    contexto  = request.get_json() 
    cedula    = contexto.get("cedula")
    nombre    = contexto.get("nombre")
    apellido  = contexto.get("apellido")
    edad      = contexto.get("edad")
    telefono  = contexto.get("telefono")
    email     = contexto.get("email")
    try:
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT id from pacientes where cedula = %s ", (cedula,))
        paciente =cursor.fetchone()
        if paciente:
            cursor.close()
            conn.close()
            return jsonify({"estado": "error", "mensaje": f"Ya existe un paciente con la cedula {cedula}"}), 400
        cursor.execute(
            "INSERT INTO pacientes (cedula, nombre, apellido, edad, telefono, email) VALUES (%s, %s, %s, %s, %s, %s) RETURNING id",
            (cedula, nombre, apellido, edad, telefono, email)
        )
        conn.commit()
        paciente = cursor.fetchone()
        cursor.close()
        conn.close()
        return jsonify({"estado": "ok", "mensaje": "Paciente registrado exitosamente", "datos": {"paciente_id": paciente["id"]}}), 201
    except Exception as error:
        return jsonify({"estado": "error", "mensaje": "Error al registrar paciente", "detalle": str(error)}), 500
@app.route("/pacientes", methods = ["GET"])
def listar_pacientes():
    try:
    #TAREA: Implementar la logica para listar pacientes
    #obtener conexion, realizar consulta, cerrar conexion, return los registros obtenidos
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT * from pacientes ")
        pacientes = cursor.fetchall()    
        cursor.close()
        conn.close()
        return jsonify({"mensaje": "Listado obtenido exitosamente", "pacientes": pacientes}), 200

    except Exception as error:
        return jsonify({"mensaje": "Error al listar pacientes", "detalle": str(error)}), 500

if __name__ == "__main__":
    app.run(port=5004, debug=True)