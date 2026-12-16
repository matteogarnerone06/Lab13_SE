
from model.model import Model
model = Model()
grafo =  model.createGraph()

cammino,costo = model.ricerca_cammino("G234065",0.75)
print(cammino)