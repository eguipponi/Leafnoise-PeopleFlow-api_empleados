# Librerias
from pymongo import MongoClient
from datetime import datetime

# Conexión local a MongoDB
client = MongoClient("mongodb://localhost:27017")

# Creamos/seleccionamos la base de datos
db = client["popleflow"]

# Creamos/seleccionamos la colección de empleados
empleados_collection = db["empleados"]

# Lunes de referencia (se puede cambiar manualmente)
# Esto sirve para calcular el reporte semanal, como si fuera lunes
lunes_referencia = datetime(2024, 3, 4)

SECRET_KEY = "fSnbXgou\M(3+18%mMB9_\|sZgIz)[Pz"  # cámbiala por algo seguro

