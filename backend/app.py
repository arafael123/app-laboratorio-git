from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

usuarios = []

@app.route('/')
def home():
    return "API funcionando"

@app.route('/saludar', methods=['POST'])
def saludar():
    data = request.get_json()

    nombre = data.get('nombre')
    edad = data.get('edad')

    if not nombre or not edad:
        return jsonify({"error": "Datos incompletos"}), 400

    if not str(edad).isdigit():
        return jsonify({"error": "Edad no válida"}), 400

    usuario = {"nombre": nombre, "edad": edad}
    usuarios.append(usuario)

    return jsonify({
        "mensaje": f"Hola {nombre}, tienes {edad} años",
        "usuarios": usuarios
    })

@app.route('/usuarios', methods=['GET'])
def obtener_usuarios():
    return jsonify(usuarios)

if __name__ == '__main__':
    app.run(debug=False)