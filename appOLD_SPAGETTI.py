# app.py
from flask import Flask, Response, request, jsonify
from config import empleados_collection, lunes_referencia
from bson.objectid import ObjectId
import csv
import io
from datetime import timedelta, datetime

app = Flask(__name__)

# Ruta de prueba
@app.route("/")
def home():
    return "API de Empleados funcionando!"

# Crear un empleado
@app.route("/empleados", methods=["POST"])
def crear_empleado():
    data = request.json
    nuevo_empleado = {
        "nombre": data["nombre"],
        "apellido": data["apellido"],
        "email": data["email"],
        "puesto": data["puesto"],
        "salario": int(data["salario"]),  # convertir a número
        "fecha_ingreso": datetime.strptime(data["fecha_ingreso"], "%Y-%m-%d")  # convertir a fecha
    }
    result = empleados_collection.insert_one(nuevo_empleado)
    return jsonify({"id": str(result.inserted_id)}), 201

# Obtener todos los empleados con filtro por puesto y paginacion
@app.route("/empleados", methods=["GET"])
def obtener_empleados():
    # Parámetros
    puesto = request.args.get("puesto")
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))

    # Filtro
    filtro = {}
    if puesto:
        filtro["puesto"] = puesto

    # "Skip" para paginación
    skip = (page - 1) * limit

    # Consulta en MongoDB con filtro + paginación
    empleados_cursor = empleados_collection.find(filtro).skip(skip).limit(limit)

    empleados = []
    for emp in empleados_cursor:
        empleados.append({
            "id": str(emp["_id"]),
            "nombre": emp["nombre"],
            "apellido": emp["apellido"],
            "email": emp["email"],
            "puesto": emp["puesto"],
            "salario": emp["salario"],
            "fecha_ingreso": emp["fecha_ingreso"]
        })

    # Devuelve info de paginación
    total = empleados_collection.count_documents(filtro)
    return jsonify({
        "page": page,
        "limit": limit,
        "total": total,
        "empleados": empleados
    })

# Obtener empleado por ID
@app.route("/empleados/<id>", methods=["GET"])
def obtener_empleado(id):
    empleado = empleados_collection.find_one({"_id": ObjectId(id)})
    if empleado:
        return jsonify({
            "id": str(empleado["_id"]),
            "nombre": empleado["nombre"],
            "apellido": empleado["apellido"],
            "email": empleado["email"],
            "puesto": empleado["puesto"],
            "salario": empleado["salario"],
            "fecha_ingreso": empleado["fecha_ingreso"]
        }), 200
    else:
        return jsonify({"error": "Empleado no encontrado"}), 404

# Actualizar empleado por ID
@app.route("/empleados/<id>", methods=["PUT"])
def actualizar_empleado(id):
    data = request.json
    update_data = {
        "nombre": data.get("nombre"),
        "apellido": data.get("apellido"),
        "email": data.get("email"),
        "puesto": data.get("puesto"),
        "salario": data.get("salario"),
        "fecha_ingreso": data.get("fecha_ingreso")
    }
    result = empleados_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": update_data}
    )
    if result.matched_count > 0:
        return jsonify({"mensaje": "Empleado actualizado correctamente"}), 200
    else:
        return jsonify({"error": "Empleado no encontrado"}), 404

# Eliminar empleado por ID
@app.route("/empleados/<id>", methods=["DELETE"])
def eliminar_empleado(id):
    result = empleados_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count > 0:
        return jsonify({"mensaje": "Empleado eliminado correctamente"}), 200
    else:
        return jsonify({"error": "Empleado no encontrado"}), 404

@app.route("/empleados/masivo", methods=["POST"])
def crear_empleados_masivo():
    data = request.json  # esperamos un array de objetos
    nuevos_empleados = []

    for emp in data:
        nuevo_empleado = {
            "nombre": emp["nombre"],
            "apellido": emp["apellido"],
            "email": emp["email"],
            "puesto": emp["puesto"],
            "salario": int(emp["salario"]),
            "fecha_ingreso": datetime.strptime(emp["fecha_ingreso"], "%Y-%m-%d")
        }
        nuevos_empleados.append(nuevo_empleado)

    result = empleados_collection.insert_many(nuevos_empleados)

    return jsonify({"ids": [str(id) for id in result.inserted_ids]}), 201

# Reporte semanal del salario, utilizando la variable lunes_referencia para setear el lunes
@app.route("/reporte/salarios", methods=["GET"])
def reporte_salarios():
    # Parámetro semana (0 = semana base)
    semana = int(request.args.get("semana", 0))
    lunes_semana = lunes_referencia + timedelta(weeks=semana)
    domingo_semana = lunes_semana + timedelta(days=6)

    # Filtrar empleados por fecha_ingreso en esa semana
    filtro = {
        "fecha_ingreso": {
            "$gte": lunes_semana,
            "$lte": domingo_semana
        }
    }

    empleados_cursor = empleados_collection.find(filtro)
    empleados = list(empleados_cursor)

    # Calcular indicadores
    total_salarios = sum(emp["salario"] for emp in empleados)
    promedio_salarios = total_salarios / len(empleados) if empleados else 0

    presupuesto_por_puesto = {}
    for emp in empleados:
        puesto = emp["puesto"]
        presupuesto_por_puesto[puesto] = presupuesto_por_puesto.get(puesto, 0) + emp["salario"]

    # Crear CSV en memoria
    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(["Indicador", "Valor"])
    writer.writerow(["Presupuesto total", total_salarios])
    writer.writerow(["Sueldo promedio", promedio_salarios])

    for puesto, total in presupuesto_por_puesto.items():
        writer.writerow([f"Presupuesto puesto: {puesto}", total])

    writer.writerow([])
    writer.writerow(["ID", "Nombre", "Apellido", "Email", "Puesto", "Salario", "Fecha ingreso"])
    for emp in empleados:
        writer.writerow([
            str(emp["_id"]),
            emp.get("nombre", ""),
            emp["apellido"],
            emp["email"],
            emp["puesto"],
            emp["salario"],
            emp["fecha_ingreso"].strftime("%Y-%m-%d")  # convertir fecha a string
        ])

    response = Response(output.getvalue(), mimetype="text/csv")
    response.headers["Content-Disposition"] = "attachment; filename=reporte_salarios.csv"
    return response

if __name__ == "__main__":
    app.run(debug=True)
