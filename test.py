from model.gene import Gene
from model.model import Model
model = Model()
grafo =  model.createGraph()

cammino,costo= model.ricerca_cammino(Gene("G234065","cytoplasm"),0.75)
for i in cammino:
    print(i.id_gene, end=' ')
print(f"[{costo}]")
