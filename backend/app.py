from flask import Flask, request, jsonify

usuarios = []

app = Flask(__name__)

@app.route('/')
def home():
    return "API funcionando"

@app.route('/saludar', methods=['POST'])
def saludar():
    data = request.json
    nombre = data.get('nombre')
    edad = data.get('edad')

    if not str(edad).isdigit():
        return jsonify({"error": "Edad no válida"}), 400

    usuario = {"nombre": nombre, "edad": edad}
    usuarios.append(usuario)

    return jsonify({
        "mensaje": f"Hola {nombre}, tienes {edad} años",
        "usuarios": usuarios
    })