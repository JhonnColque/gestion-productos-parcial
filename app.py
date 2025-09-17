
from flask import Flask, jsonify, request

app = Flask(__name__)

# Datos iniciales
productos = [
    {"id": 1, "Jhonn": "Laptop", "precio": 5500},
    {"id": 2, "Juan": "Mouse", "precio": 150},
    {"id": 3, "Miguel": "Teclado", "precio": 250}
]

# Ruta principal
@app.route('/')
def home():
    return "Bienvenido al sistema de productos"

# Ruta /acerca
@app.route('/acerca')
def acerca():
    return jsonify({
        "aplicacion": "Gestion de Productos",
        "version": 1.0,
        "autor": "Jhonn Ademar Colque Huanca"
    })

# Obtener todos los productos
@app.route('/productos', methods=['GET'])
def get_productos():
    return jsonify(productos)

# Obtener producto por ID
@app.route('/productos/<int:id>', methods=['GET'])
def get_producto(id):
    for producto in productos:
        if producto["id"] == id:
            return jsonify(producto)
    return jsonify({"error": "Producto no encontrado"}), 404

# Insertar producto nuevo
@app.route('/productos', methods=['POST'])
def add_producto():
    nuevo = request.get_json()
    if not nuevo or "nombre" not in nuevo or "precio" not in nuevo:
        return jsonify({"error": "Datos inválidos"}), 400
    nuevo_id = max(p["id"] for p in productos) + 1
    nuevo_producto = {
        "id": nuevo_id,
        "nombre": nuevo["nombre"],
        "precio": nuevo["precio"]
    }
    productos.append(nuevo_producto)
    return jsonify({"mensaje": "Producto agregado correctamente"})

# Eliminar producto por ID
@app.route('/productos/<int:id>', methods=['DELETE'])
def delete_producto(id):
    global productos
    for producto in productos:
        if producto["id"] == id:
            productos = [p for p in productos if p["id"] != id]
            return jsonify({"mensaje": "Producto eliminado correctamente"})
    return jsonify({"error": "Producto no encontrado"}), 404

if __name__ == '__main__':
    app.run(debug = True)