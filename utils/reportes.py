import csv
import io
from flask import Response
from datetime import timedelta
from config import empleados_collection, lunes_referencia

def generar_reporte_salarios(semana=0):
    lunes_semana = lunes_referencia + timedelta(weeks=semana)
    domingo_semana = lunes_semana + timedelta(days=6)

    filtro = {
        "fecha_ingreso": {
            "$gte": lunes_semana,
            "$lte": domingo_semana
        }
    }

    empleados_cursor = empleados_collection.find(filtro)
    empleados = list(empleados_cursor)

    total_salarios = sum(emp["salario"] for emp in empleados)
    promedio_salarios = total_salarios / len(empleados) if empleados else 0

    presupuesto_por_puesto = {}
    for emp in empleados:
        puesto = emp["puesto"]
        presupuesto_por_puesto[puesto] = presupuesto_por_puesto.get(puesto, 0) + emp["salario"]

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
            emp["fecha_ingreso"].strftime("%Y-%m-%d")
        ])

    response = Response(output.getvalue(), mimetype="text/csv")
    response.headers["Content-Disposition"] = "attachment; filename=reporte_salarios.csv"
    return response
