from flask import Blueprint, jsonify, request
from api.modelos.peliculas_favs import PeliculasFavs

peliculas_bp = Blueprint("peliculasFavs", __name__)


peliculas = [  #como no hay base de datos guardaré la info aqui de momento
    PeliculasFavs(
        id=1,
        director="Christopher Nolan",
        saga="Batman",
        genero="Acción",
        protagonista="Bruce Wayne"
    ),
    PeliculasFavs(
        id=2,
        director="Peter Jackson",
        saga="El Señor de los Anillos",
        genero="Fantasía",
        protagonista="Frodo"
    )

] 

next_pelicula_id = 3

def generate_pelicula_id():
    global next_pelicula_id
    current_id = next_pelicula_id
    next_pelicula_id += 1
    return current_id


@peliculas_bp.route("/peliculasFavs", methods=["GET"])
def get_peliculas():  
    return jsonify([pelicula.serialize() for pelicula in peliculas])    



@peliculas_bp.route("/peliculasFavs", methods=["POST"]) 
def create_pelicula(silent=True):  # silent=True protege de que se rompa la peticion y devuelve None si algo va mal, yo decido la respuesta
    data = request.get_json()

    if not data:
        return jsonify({"msg":" Algo del body falta (JSON incompleto)."})
    
    filas_requeridas =  ["director", "saga", "genero", "protagonista"]
    filas_faltantes = [fila for fila in filas_requeridas if not data.get(fila)]

    if filas_faltantes:
        return jsonify({
            "error": "Missing required fields",
            "fields": filas_faltantes
        })

    nueva_pelicula = PeliculasFavs(
        id=generate_pelicula_id(),
        director=data["director"],
        saga=data["saga"],
        genero=data["genero"],
        protagonista=data["protagonista"]
    )

    peliculas.append(nueva_pelicula)

    return jsonify(nueva_pelicula.serialize()), 200