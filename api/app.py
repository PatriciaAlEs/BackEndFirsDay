from flask import Flask
from rutas.libros_rutas import libros_bp
from rutas.peliculas_rutas import peliculas_bp

app = Flask(__name__)
app.register_blueprint(libros_bp)
app.register_blueprint(peliculas_bp)






if __name__ == "__main__":
    app.run(debug=True)



