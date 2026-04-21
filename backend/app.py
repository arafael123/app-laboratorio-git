from flask import Flask, request, jsonify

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

    mensaje = f"Hola {nombre}, tienes {edad} años"
    return jsonify({"mensaje": mensaje})

if __name__ == '__main__':
    app.run(debug=True)