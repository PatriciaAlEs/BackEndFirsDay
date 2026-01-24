from flask import Blueprint, jsonify, request
from api.modelos.libros_favs import LibrosFavs

libros_bp = Blueprint("librosFavs", __name__)

libros = [  # como no hay base de datos guardaré la info aqui de momento
    LibrosFavs(
        id=1,
        titulo="Lightlark",
        autor="Alex Aster",
        saga="Lightlark",
        genero="Fantasía",
        protagonista="Isla Crown"
    ),
    LibrosFavs(
        id=2,
        titulo="Una corte de rosas y espinas",
        autor="Sarah J. Maas",
        saga="Una corte de rosas y espinas",
        genero="Fantasía",
        protagonista="Feyre Archeron"
    )
]  

next_libro_id = 3

def generate_libro_id():
    global next_libro_id
    current_id = next_libro_id
    next_libro_id += 1
    return current_id


@libros_bp.route("/librosFavs", methods=["GET"])
def get_libros():
    return jsonify([libro.serialize() for libro in libros])  # importar jsonify



@libros_bp.route("/librosFavs", methods=["POST"])
def create_libro():
    data = request.get_json(silent=True)   # silent=True protege de que se rompa la peticion y devuelve None si algo va mal, yo decido la respuesta

    nuevo_libro = LibrosFavs(
        id=generate_libro_id(),
        titulo = data["titulo"],
        autor = data["autor"],
        saga=data["saga"],
        genero = data["genero"],
        protagonista = data["protagonista"]
    )

    libros.append(nuevo_libro)
    
    return jsonify(nuevo_libro.serialize()), 200


@libros_bp.route("/librosFavs/<int:libro_id>", methods=["DELETE"])
def delete_libro(libro_id):

    libro_a_eliminar = None

    for libro in libros:
        if libro.id == libro_id:
            libro_a_eliminar = libro
            break
    
    if not libro_a_eliminar:
        return jsonify({"msg": f"Libro con id {libro_id} no encontrado"}), 404
    
    libros.remove(libro_a_eliminar)

    return jsonify({"msg": f"Libro con id {libro_id} eliminado correctamente"}), 200
        