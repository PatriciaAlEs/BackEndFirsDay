from flask import Blueprint, jsonify, request
from api.modelos.libros_favs import LibrosFavs

libros_bp = Blueprint("librosFavs", __name__)

libros = [  # como no hay base de datos guardaré la info aqui de momento
    LibrosFavs(
        titulo="Lightlark",
        autor="Alex Aster",
        saga="Lightlark",
        genero="Fantasía",
        protagonista="Isla Crown"
    ),
    LibrosFavs(
        titulo="Una corte de rosas y espinas",
        autor="Sarah J. Maas",
        saga="Una corte de rosas y espinas",
        genero="Fantasía",
        protagonista="Feyre Archeron"
    )
]  


@libros_bp.route("/librosFavs", methods=["GET"])
def get_libros():
    return jsonify([libro.serialize() for libro in libros])  #importar jsonify

@libros_bp.route("/librosFavs", methods=["POST"])
def create_libro():
    data = request.json

    nuevo_libro = LibrosFavs(
        titulo = data["titulo"],
        autor = data["autor"],
        saga=data["saga"],
        genero = data["genero"],
        protagonista = data["protagonista"]
    )

    libros.append(nuevo_libro)
    
    return jsonify(nuevo_libro.serialize()), 200