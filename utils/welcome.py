from flask import render_template_string, current_app

def pagina_bienvenida():
    html = """
    <html>
    <head>
        <title>PeopleFlow &#x27A4;</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            h1 { color: #2c3e50; }
            table { border-collapse: collapse; width: 100%; margin-top: 20px; }
            th, td { border: 1px solid #ddd; padding: 8px; }
            th { background-color: #f4f4f4; }
            tr:hover { background-color: #f9f9f9; }
        </style>
    </head>
    <body>
        <h1>PeopleFlow &#x27A4;</h1>
        <h2>Bienvenido a la API de Gestion de Empleados</h2>
        <p>Estas son las rutas disponibles:</p>
        <table>
            <tr>
                <th>Ruta</th>
                <th>Método</th>
                <th>Descripción</th>
                <th>Parámetros</th>
            </tr>
            <tr>
                <td>/empleados</td>
                <td>POST</td>
                <td>Crear un nuevo empleado</td>
                <td>JSON: nombre, apellido, email, puesto, salario, fecha_ingreso</td>
            </tr>
            <tr>
                <td>/empleados</td>
                <td>GET</td>
                <td>Listar empleados con filtros y paginación</td>
                <td>Query: puesto, page, limit</td>
            </tr>
            <tr>
                <td>/empleados/&lt;id&gt;</td>
                <td>GET</td>
                <td>Obtener un empleado por ID</td>
                <td>Path: id</td>
            </tr>
            <tr>
                <td>/empleados/&lt;id&gt;</td>
                <td>PUT</td>
                <td>Actualizar un empleado por ID</td>
                <td>Path: id, JSON con campos a actualizar</td>
            </tr>
            <tr>
                <td>/empleados/&lt;id&gt;</td>
                <td>DELETE</td>
                <td>Eliminar un empleado por ID</td>
                <td>Path: id</td>
            </tr>
            <tr>
                <td>/empleados/masivo</td>
                <td>POST</td>
                <td>Carga masiva de empleados</td>
                <td>JSON: array de empleados</td>
            </tr>
            <tr>
                <td>/reporte/salarios</td>
                <td>GET</td>
                <td>Generar reporte semanal de salarios en CSV</td>
                <td>Query: semana (int)</td>
            </tr>
        </table>
    </body>
    </html>
    """
    return render_template_string(html)

def pagina_bienvenida_tenica():
    rutas = []
    for rule in current_app.url_map.iter_rules():
        # Excluimos rutas internas de Flask (como static)
        if "static" in rule.endpoint:
            continue

        rutas.append({
            "ruta": str(rule),
            "metodos": ", ".join(rule.methods - {"HEAD", "OPTIONS"}),
            "endpoint": rule.endpoint
        })

    html = """
    <html>
    <head>
        <title>PeopleFlow &#x27A4;</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            h1 { color: #2c3e50; }
            table { border-collapse: collapse; width: 100%; margin-top: 20px; }
            th, td { border: 1px solid #ddd; padding: 8px; }
            th { background-color: #f4f4f4; }
            tr:hover { background-color: #f9f9f9; }
        </style>
    </head>
    <body>
        <h1>PeopleFlow &#x27A4;</h1>
        <h2>Bienvenido a la API de Gestión de Empleados (Formato Tecnico)</h2>
        <p>Estas son las rutas disponibles:</p>
        <table>
            <tr>
                <th>Ruta</th>
                <th>Método(s)</th>
                <th>Endpoint</th>
            </tr>
            {% for r in rutas %}
            <tr>
                <td>{{ r.ruta }}</td>
                <td>{{ r.metodos }}</td>
                <td>{{ r.endpoint }}</td>
            </tr>
            {% endfor %}
        </table>
    </body>
    </html>
    """
    return render_template_string(html, rutas=rutas)
