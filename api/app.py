from flask import Flask
from api.rutas.libros_rutas import libros_bp
from api.rutas.peliculas_rutas import peliculas_bp

app = Flask(__name__)
app.json.ensure_ascii = False



app.register_blueprint(libros_bp)
app.register_blueprint(peliculas_bp)






if __name__ == "__main__":
    app.run(debug=True)



