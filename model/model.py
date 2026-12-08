from collections import deque
import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._lista_stazioni=DAO.get_all_stazioni()
        self._dizionario_stazioni={s.id:s for s in self._lista_stazioni}
        self._lista_tratte=DAO.get_all_tratte()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        for tratta in self._lista_tratte:
            if tratta.anno <=year:
                s1=self._dizionario_stazioni[tratta.id_stazione1]
                s2=self._dizionario_stazioni[tratta.id_stazione2]
                if s1 is not None and s2 is not None:
                    self.G.add_edge(s1,s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return sorted(self.G.nodes(),key=lambda s: s.id)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node) #OPPURE len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G) #OPPURE len(list(nx.connected_components(self.G))

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)

        if set(a)!=set(b) or set(a)!=set(c):
            raise ValueError("Discrepanza tra gli algoritmi di visita")

        return a

    def get_reachable_bfs_tree(self,start):
        albero=nx.bfs_tree(self.G,start)
        #Un albero è un grafo!
        lista_stazioni_raggiungibili=list(albero.nodes())
        lista_stazioni_raggiungibili.remove(start)
        return lista_stazioni_raggiungibili

    def get_reachable_iterative(self, start):
        visitati = []
        da_visitare = deque([start])

        while da_visitare:
            corrente = da_visitare.popleft()
            for vicino in self.G.neighbors(corrente):
                if vicino not in visitati and vicino != start:
                    visitati.append(vicino)
                    da_visitare.append(vicino)

        return visitati

    def get_reachable_recursive(self, start):
        visitati=set()
        elenco_nodi=[]
        def ricorsione(nodo):
            visitati.add(nodo)
            elenco_nodi.append(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        ricorsione(start)
        elenco_nodi.remove(start)
        return elenco_nodi
