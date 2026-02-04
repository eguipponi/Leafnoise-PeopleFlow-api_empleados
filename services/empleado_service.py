from bson.objectid import ObjectId
from config import empleados_collection
from models.empleado import Empleado

class EmpleadoService:

    @staticmethod
    def crear_empleado(data):
        empleado = Empleado(**data)
        result = empleados_collection.insert_one(empleado.to_dict())
        return str(result.inserted_id)

    @staticmethod
    def crear_empleados_masivo(data_list):
        empleados = [Empleado(**emp).to_dict() for emp in data_list]
        result = empleados_collection.insert_many(empleados)
        return [str(id) for id in result.inserted_ids]

    @staticmethod
    def obtener_empleados(filtro={}, skip=0, limit=10):
        cursor = empleados_collection.find(filtro).skip(skip).limit(limit)
        return [EmpleadoService._map_empleado(emp) for emp in cursor]

    @staticmethod
    def contar_empleados(filtro={}):
        return empleados_collection.count_documents(filtro)

    @staticmethod
    def obtener_empleado_por_id(id):
        emp = empleados_collection.find_one({"_id": ObjectId(id)})
        return EmpleadoService._map_empleado(emp) if emp else None

    @staticmethod
    def actualizar_empleado(id, data):
        result = empleados_collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": data}
        )
        return result.matched_count > 0

    @staticmethod
    def eliminar_empleado(id):
        result = empleados_collection.delete_one({"_id": ObjectId(id)})
        return result.deleted_count > 0

    @staticmethod
    def _map_empleado(emp):
        return {
            "id": str(emp["_id"]),
            "nombre": emp.get("nombre"),
            "apellido": emp.get("apellido"),
            "email": emp.get("email"),
            "puesto": emp.get("puesto"),
            "salario": emp.get("salario"),
            "fecha_ingreso": emp.get("fecha_ingreso").strftime("%Y-%m-%d")
        }
