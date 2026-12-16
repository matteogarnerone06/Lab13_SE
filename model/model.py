import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._lista_geni = []
        self._dizionario_geni = {}
        self._grafo = None
        self._soluzione_migliore = []
        self._costo_massimo = 0
    # Legge i geni dal database, solo la prima volta
    def _leggi_geni(self):
        if len(self._lista_geni) == 0:
            self._lista_geni = DAO.read_all_genes()
            for g in self._lista_geni:  # Dalla lista costruisco anche il dizionario
                self._dizionario_geni[g.id_gene] = g


    # ESERCIZIO 1, GIÀ IMPLEMENTATO: costruzione del grafo.
    # Legge tutte le righe di interazione dal database ed elimina in Python
    # gli autoanelli e le coppie già inserite nell'altro verso
    def createGraph(self):
        self._leggi_geni()

        if self._grafo is not None:
            return self._grafo

        grafo = nx.Graph()
        grafo.add_nodes_from(self._lista_geni)

        for row in DAO.read_all_raw_interactions():
            gene1 = self._dizionario_geni[row["id_gene1"]]
            gene2 = self._dizionario_geni[row["id_gene2"]]
            if gene1 == gene2:  # Un gene che interagisce con se stesso: non è un arco
                continue
            if not grafo.has_edge(gene1, gene2):  # Se la coppia c'è già (nell'altro verso) non la inserisco di nuovo
                grafo.add_edge(gene1, gene2, correlazione=float(row["correlazione"]))

        self._grafo = grafo
        return self._grafo


    def ricerca_cammino(self, gene_sorgente, soglia):
        """
        ESERCIZIO 2: ricerca ricorsiva del cammino di costo massimo.
        :param gene_sorgente: il gene da cui partire
        :param soglia: soglia minima (esclusa) del peso degli archi
        :return: una tupla (cammino, costo), dove cammino è una lista di Gene.
                 Se non si può percorrere alcun arco, ([gene_sorgente], 0).
        """
        # TODO
        self._ricorsione(gene_sorgente,soglia,[])
        return self._soluzione_migliore, self._costo_massimo

    def _ricorsione(self,partenza,soglia,parziale):
        costo = self._calcolo_costo(parziale)
        if costo >= self._costo_massimo:
            self._costo_massimo = costo
            self._soluzione_migliore = parziale

        for arco in self._grafo.edges():

            id_1 = arco[0]
            id_2 = arco[1]

            if partenza != id_1.id_gene or id_1.id_gene == id_2.id_gene or id_2.id_gene in parziale:
                continue

            try:
                peso = self._grafo[id_1][id_2]["correlazione"]
            except KeyError:
                continue

            if peso <= soglia:
                continue

            if id_1.id_gene not in parziale:
                parziale.append(id_1.id_gene)
            parziale.append(id_2.id_gene)
            self._ricorsione(id_2.id_gene,soglia,parziale)
            parziale.pop()



    def _calcolo_costo(self,parziale):

        costo = 0
        for i in range(len(parziale)-1):
            costo += self._grafo[parziale[i]][parziale[i+1]]["correlazione"]


        return costo
