from flask import Flask, request
from routes.empleado_routes import empleado_bp
from routes.auth_routes import auth_bp
from utils.reportes import generar_reporte_salarios
from utils.welcome import pagina_bienvenida
from utils.auth_middleware import token_requerido

app = Flask(__name__)

# Registrar blueprints
app.register_blueprint(empleado_bp)
app.register_blueprint(auth_bp)

@app.route("/")
@token_requerido
def home():
    return pagina_bienvenida()

@app.route("/reporte/salarios", methods=["GET"])
@token_requerido
def reporte_salarios():
    semana = int(request.args.get("semana", 0))
    return generar_reporte_salarios(semana)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
