from flask import Flask, jsonify


class PeliculasFavs:

    tipo = 'pelicula'  #  siempre será el mismo tipo de cosa fav dentro de esta clase ---> pelicula

    def __init__(self, id, director, saga, genero, protagonista):
        self.id = id
        self.director = director
        self.saga = saga
        self.genero = genero
        self.protagonista = protagonista 
    


    def serialize(self):   # el serialize permite que mi objeto se convierta en JSON
        return {
            "id": self.id,
            "tipo": self.tipo,
            "director": self.director,
            "saga": self.saga,
            "genero": self.genero,
            "protagonista": self.protagonista
        }