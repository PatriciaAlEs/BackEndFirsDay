from flask import Flask, jsonify


class PeliculasFavs:

    tipo = 'pelicula'  #  siempre será el mismo tipo de cosa fav dentro de esta clase ---> pelicula

    def __init__(self, director, saga, genero, protagonista):
        self.director = director
        self.saga = saga
        self.genero = genero
        self.protagonista = protagonista 