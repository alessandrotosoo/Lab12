import networkx as nx
from database.dao import DAO
from model.archi import Arco

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()
        self.sub_G = nx.Graph()

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        dao = DAO()
        lista_cammino = dao.get_cammino()
        self.G.clear()
        self.lista_archi = []
        for cammino in lista_cammino:
            self.lista_archi.append(Arco(cammino[0], cammino[1], cammino[2]))
            if cammino[3] <= year:
                self.G.add_edge(cammino[0], cammino[1], weight=cammino[2])
        self.lista_magazzini = dao.get_magazzini()

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        max = float('-inf')
        min = float('inf')
        for u,v in self.G.edges():
            if self.G[u][v]['weight'] > max:
                max = self.G[u][v]['weight']
            if self.G[u][v]['weight'] < min:
                min = self.G[u][v]['weight']

        return min, max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        minori = 0
        maggiori = 0
        for u, v in self.G.edges():
            if self.G[u][v]['weight'] > soglia:
                maggiori += 1
            elif self.G[u][v]['weight'] < soglia:
                minori += 1

        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    def ricerca_rotta_minima(self, soglia):
        self.sub_G.clear()
        for u, v in self.G.edges():
            if self.G[u][v]['weight'] > soglia:
                self.sub_G.add_edge(u, v, weight=self.G[u][v]['weight'])

        cammini = nx.all_pairs_dijkstra(self.sub_G)
        cammino_più_breve = []
        peso_minimo = float('inf')
        for tupla in cammini:
            tupla_dizionari = tupla[1]
            dizionari_pesi = tupla_dizionari[0]
            dizionario_cammini = tupla_dizionari[1]

            for cammino in dizionario_cammini:
                if len(dizionario_cammini[cammino]) >= 3 and dizionari_pesi[cammino] < peso_minimo:
                    cammino_più_breve = dizionario_cammini[cammino]
                    peso_minimo = dizionari_pesi[cammino]

        return cammino_più_breve