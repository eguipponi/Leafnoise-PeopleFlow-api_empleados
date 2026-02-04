from datetime import datetime

class Empleado:
    def __init__(self, nombre, apellido, email, puesto, salario, fecha_ingreso):
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.puesto = puesto
        self.salario = int(salario)
        self.fecha_ingreso = datetime.strptime(fecha_ingreso, "%Y-%m-%d")

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "apellido": self.apellido,
            "email": self.email,
            "puesto": self.puesto,
            "salario": self.salario,
            "fecha_ingreso": self.fecha_ingreso
        }
