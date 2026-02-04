from flask import Blueprint, request, jsonify
from services.empleado_service import EmpleadoService
from utils.auth_middleware import token_requerido

empleado_bp = Blueprint("empleado_bp", __name__)

@empleado_bp.route("/empleados", methods=["POST"])
@token_requerido
def crear_empleado():
    data = request.json
    id = EmpleadoService.crear_empleado(data)
    return jsonify({"id": id}), 201

@empleado_bp.route("/empleados/masivo", methods=["POST"])
@token_requerido
def crear_empleados_masivo():
    data = request.json
    ids = EmpleadoService.crear_empleados_masivo(data)
    return jsonify({"ids": ids}), 201

@empleado_bp.route("/empleados", methods=["GET"])
@token_requerido
def obtener_empleados():
    puesto = request.args.get("puesto")
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))
    skip = (page - 1) * limit

    filtro = {}
    if puesto:
        filtro["puesto"] = puesto

    empleados = EmpleadoService.obtener_empleados(filtro, skip, limit)
    total = EmpleadoService.contar_empleados(filtro)

    return jsonify({
        "page": page,
        "limit": limit,
        "total": total,
        "empleados": empleados
    })

@empleado_bp.route("/empleados/<id>", methods=["GET"])
@token_requerido
def obtener_empleado(id):
    emp = EmpleadoService.obtener_empleado_por_id(id)
    if emp:
        return jsonify(emp), 200
    return jsonify({"error": "Empleado no encontrado"}), 404

@empleado_bp.route("/empleados/<id>", methods=["PUT"])
@token_requerido
def actualizar_empleado(id):
    data = request.json
    ok = EmpleadoService.actualizar_empleado(id, data)
    return jsonify({"mensaje": "Empleado actualizado"}) if ok else (jsonify({"error": "Empleado no encontrado"}), 404)

@empleado_bp.route("/empleados/<id>", methods=["DELETE"])
@token_requerido
def eliminar_empleado(id):
    ok = EmpleadoService.eliminar_empleado(id)
    return jsonify({"mensaje": "Empleado eliminado"}) if ok else (jsonify({"error": "Empleado no encontrado"}), 404)
