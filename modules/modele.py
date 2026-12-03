from modules.graph import *
from random import random, randint

class modele:
    def __init__(self, type_graph='rouge_bleu', poids=None, nb_attributs = 1):
        '''
        type_graph : str ; type de graphe à générer ("rouge_bleu" ou "vector_graph")
        poids : float list ; liste des poids des attributs du graphe (None si aléatoire sinon fixés)
        '''
        self.type_graph = type_graph
        self.poids = poids
        self.nb_attributs = nb_attributs
        if type_graph == 'rouge_bleu' or nb_attributs == 1:
            node1 = node("B1", "blue")
            node2 = node("R1", "red")
            self.graph = graph([node1, node2], colors={"blue":1, "red":1})
            self.graph.add_edges(node1, node2)
        elif type_graph == 'vector_graph' and nb_attributs > 1:
            if self.poids is None:
                self.poids = np.random.dirichlet(np.ones(nb_attributs)) #Initialise des poids aléatoires entre 0 et 1
            node1 = vector_node("N1", [0]*nb_attributs)                 #dont la somme vaut 1
            node2 = vector_node("N2", [1]*nb_attributs)
            self.graph = graph([node1, node2], type_graph=type_graph)
            self.graph.add_edges(node1, node2)

    def get_graph(self):
        return self.graph

    def get_poids(self):
        return self.poids

    def get_prox(self, node1, node2):
        '''
        Calcule la correlation entre deux noeuds du graphe
        '''
        assert self.type_graph == 'vector_graph'
        W = self.poids
        X = node1.get_attributs()
        Y = node2.get_attributs()
        d = np.abs(np.dot(X,W) - np.dot(Y,W))
        return d
    
    def attachement_pref(self, n,  r, rho):
        '''
        n : int ; nombre de noeuds dans le modele
        r ; float : probabilité qu'un nouveau noeud soit rouge ; dans le cas vectorisé proba d'avoir un attribut à 1
        rho ; float : probabilité d'avoir une arete entre deux noeuds de couleurs differentes ; dans le cas vectorisé
        rayon de la boule de proximité pour accepter la liaison
        '''
        if r > 1/2 or r < 0:
            raise ValueError("r doit etre entre 0 et 1/2")
        if rho < 0 or rho > 1:
            raise ValueError("rho doit etre entre 0 et 1")

        liste = self.graph.get_nodes().copy() #liste pour choisir les noeuds proportionnellement avec leur nombre de connexions
        cpt = len(liste)

        while cpt < n:
            if self.type_graph == 'rouge_bleu':
            #On choisit la couleur du nouveau noeud
                if np.random.rand() < r :
                    new_node = node(f"R{self.graph.get_colors()["red"] + 1}", "red")
                else:
                    new_node = node(f"B{self.graph.get_colors()["blue"] + 1}", "blue")
                new_node_color = new_node.get_color()
            elif self.type_graph == 'vector_graph':
                attributs = [1 if np.random.rand() < r else 0 for _ in range(self.nb_attributs)]
                new_node = vector_node(f"N{len(self.graph.get_nodes())+1}", attributs)

            # Homophilie, tant qu'on relie pas deux noeuds on continue a en choisir un nouveau aléatoirement selon son nb d'aretes
            # while True:
            #     node_chosen = liste[randint(0, len(liste)-1)]
            #     if (node_chosen.get_color() == new_node_color) or random() < rho:
            #         self.graph.add_node(new_node)
            #         self.graph.add_edges(node_chosen, new_node)
            #         liste.append(new_node)
            #         liste.append(node_chosen)
            #         self.graph.add_color(new_node_color)
            #         cpt += 1
            #         break
            while True:
                n_degrees = np.array([node.get_degree() for node in self.graph.get_nodes()])
                g_degree = self.graph.get_degree()
                p = n_degrees / g_degree #Associe à chaque noeud sa probabilité d'être choisi proportionnellement à son degré
                node_chosen = np.random.choice(self.graph.get_nodes(), p=p)
                if self.type_graph == 'rouge_bleu':
                    if (node_chosen.get_color() == new_node_color) or np.random.rand() < rho:
                        self.graph.add_node(new_node)
                        self.graph.add_edges(node_chosen, new_node)
                        self.graph.add_color(new_node_color)
                        cpt += 1
                        break
                elif self.type_graph == 'vector_graph':
                    if self.get_prox(node_chosen, new_node) < rho:
                        self.graph.add_node(new_node)
                        self.graph.add_edges(node_chosen, new_node)
                        cpt += 1
                        break
                