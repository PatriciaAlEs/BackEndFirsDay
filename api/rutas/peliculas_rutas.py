from flask import Blueprint, jsonify, request
from api.modelos.peliculas_favs import PeliculasFavs

peliculas_bp = Blueprint("peliculasFavs", __name__)


peliculas = [  #como no hay base de datos guardaré la info aqui de momento
    PeliculasFavs(
        director="Christopher Nolan",
        saga="Batman",
        genero="Acción",
        protagonista="Bruce Wayne"
    ),
    PeliculasFavs(
        director="Peter Jackson",
        saga="El Señor de los Anillos",
        genero="Fantasía",
        protagonista="Frodo"
    )

] 

@peliculas_bp.route("/peliculasFavs", methods=["GET"])
def get_peliculas():
    return jsonify([pelicula.serialize() for pelicula in peliculas])    

@peliculas_bp.route("/peliculasFavs", methods=["POST"]) 
def create_pelicula():
    data = request.get_json()

    nueva_pelicula = PeliculasFavs(
        director=data["director"],
        saga=data["saga"],
        genero=data["genero"],
        protagonista=data["protagonista"]
    )

    peliculas.append(nueva_pelicula)

    return jsonify(nueva_pelicula.serialize()), 200