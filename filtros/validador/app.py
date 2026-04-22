from flask import Flask, request, jsonify
import re

app = Flask(__name__)

@app.route("/filtros/validar", methods = ["POST"])
def validar():
    try:    
        contexto = request.get_json() 
        cedula    = contexto.get("cedula")
        nombre    = contexto.get("nombre")
        apellido  = contexto.get("apellido")
        edad      = contexto.get("edad")
        telefono  = contexto.get("telefono")
        email     = contexto.get("email")
        if not cedula or len(cedula) != 10:
            return jsonify({"estado": "error", "mensaje": "La cedula debe contener exactamente 10 digitos"}), 400
        if not nombre or not apellido:
            return jsonify({"estado": "error", "mensaje": "Nombre y apellido son obligatorios"}), 400
        if edad is None:
            return jsonify({"estado": "error", "mensaje": "La edad es obligatoria"}), 400
        if not isinstance(edad, int) or edad < 0 or edad > 150:
            return jsonify({"estado": "error", "mensaje": "La edad debe ser un numero entero entre 0 y 150"}), 400
        if not telefono or len(telefono) > 15:
            return jsonify({"estado": "error", "mensaje": "El telefono debe tener como maximo 15 caracteres"}), 400
        if email and not re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email):
            return jsonify({"estado": "error", "mensaje": "Ingrese un email valido"}), 400
        return jsonify({"estado": "ok", "datos": {}, "mensaje": "Datos validados correctamente"})
    except Exception as error:
        return jsonify({"estado":"error","mensaje": "Error al validar los datos"}), 500

if __name__ == "__main__":
    app.run(port=5003, debug=True)