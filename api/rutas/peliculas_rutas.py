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



@peliculas_bp.route("/peliculasFavs/<int:pelicula_id>", methods=["GET"])
def get_one_elicula(pelicula_id):
    
    pelicula_fav = None

    for pelicula in peliculas:
        if pelicula.id == pelicula_id:
            pelicula_fav = pelicula
            break

    if not pelicula_fav:
       return jsonify({"msg": f"Pelicula con id {pelicula_id} no encontrada"}), 404
    

    return jsonify({
        "msg": f"Pelicula con id {pelicula_id} encontrada correctamente",
        "pelicula": pelicula_fav.serialize()
    }), 200



@peliculas_bp.route("/peliculasFavs", methods=["POST"]) 
def create_pelicula(silent=True): 
     # silent=True protege de que se rompa la peticion y devuelve None si algo va mal, yo decido la respuesta
     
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


@peliculas_bp.route("/peliculasFavs/<int:pelicula_id>", methods=["DELETE"])
def delete_pelicula(pelicula_id):

    # Uso next() para buscar UN elemento en una colección, porque devuelve el primer elemento de algo recorrible, puedo poner la condición en la misma línea, y le paso un valor por defecto (None) por si no existe ningún elemento que cumpla la condición.
    pelicula_a_eliminar = next(
        (peli for peli in peliculas if peli.id == pelicula_id),
        None)
    
    if not pelicula_a_eliminar:
        return jsonify({"msg": f"Pelicula con id {pelicula_id} no encontrada"}), 404
    
    peliculas.remove(pelicula_a_eliminar)

    return jsonify({"msg": f"Pelicula con id {pelicula_id} eliminada satisfactoriamente"}), 200


# METODO DELETE
# para eliminar todas las peliculas usamos el metodo clear() elimina todo lo que haya dentro de la lista 
@peliculas_bp.route("/peliculasFavs", methods=["DELETE"])
def eliminar_peliculas():
    
    peliculas.clear()

    return jsonify({"msg": f"Todas las peliculas eliminadas correctamente"}), 200



# METODO PUT
# obtenemos el JSON enviado en la request (importamos request a traves de flask)
# silent=True para que flask no lance error si el JSON está incompleto y asi devuelve None y  no se rompe y nos deja manerar la respuesta con el return y mandar un mensaje. 
# buscamos la pelicula a editar dentro de la lista comparando el id con el id de la ruta dinamica-
# si no existe manejamos el error, si el body tiene json no valio manejamos el error.
#definimos los campos obligarios para editar, el PUT espera recibir todos los campos.
# comprobamos que este todos los campos obligatorios. Si falta alguno devolvemos un mensaje de error indicando cuales.
# si está todo bien sobreescribimos los datos de cada campo y devolvemos mensaje de exito con la info que ha sido actualizada
@peliculas_bp.route("/peliculasFavs/<int:pelicula_id>", methods=["PUT"])
def edit_pelicula(pelicula_id):

    data = request.get_json(silent=True)

    pelicula_a_editar = next(
        (peli for peli in peliculas if peli.id == pelicula_id),
        None)

    if not pelicula_a_editar:
            return jsonify({"msg": f"Pelicula con id {pelicula_id} no existe"}), 404 
    
    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    required_fields = ["director", "saga", "genero", "protagonista"]
    missing_fields = [f for f in required_fields if not data.get(f)]
    
    if missing_fields:
        return jsonify({
            "error": "Missing required fields",
            "fields": missing_fields
        }), 400

      # sobrescribimos los datos uno a uno
    pelicula_a_editar.director = data["director"]
    pelicula_a_editar.saga = data["saga"]
    pelicula_a_editar.genero = data["genero"]
    pelicula_a_editar.protagonista = data["protagonista"]
    
    return jsonify({
        "msg": f"Pelicula con id {pelicula_id} editada correctamente",
        "pelicula": pelicula_a_editar.serialize()
    }), 200


