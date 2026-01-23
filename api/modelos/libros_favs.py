from flask import Flask, jsonify


class LibrosFavs:

    tipo = 'libro'  #  siempre será el mismo tipo de cosa fav dentro de esta clase ---> libro

    def __init__(self, id, titulo, autor, saga, genero, protagonista):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.saga = saga
        self.genero = genero   
        self.protagonista = protagonista

    def serialize(self):   # el serialize permite que mi objeto se convierta en JSON
        return {
            "id": self.id,
            "tipo": self.tipo,
            "titulo": self.titulo,
            "autor": self.autor,
            "saga": self.saga,
            "genero": self.genero,
            "protagonista": self.protagonista
        }