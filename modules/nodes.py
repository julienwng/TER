class node:
    def __init__(self, label="", color="", neighb=None):
        '''
        label: string; nom du noeud/sommet
        color: string; couleur du noeud/sommet
        neighb: node set; voisins du noeud
        '''
        self.label = label
        self.color = color
        self.neighb = set() if neighb is None else set(neighb)

    def get_label(self):
        return self.label

    def get_color(self):
        return self.color

    def get_neighb(self):
        return self.neighb
    
    def get_degree(self):
        return len(self.neighb)
    
    def change_label(self, label):
        self.label = label

    def change_color(self, color):
        self.color = color

    def add_neighb(self, neighb):
        self.neighb.add(neighb)

    def remove_neighb(self, neighb):
        self.neighb.remove(neighb)

class vector_node:
    def __init__(self, label="", attributs=[], neighb=None):
        '''
        Le noeud possède désormais un vecteur d'attributs (liste de 0 ou 1)
        label: string; nom du noeud/sommet
        attributs: int list; liste d'attributs du noeud (1 s'il le possède, 0 sinon)
        neighb: node set; voisins du noeud
        '''
        self.label = label
        self.attributs = attributs
        self.neighb = set() if neighb is None else set(neighb)
        self.degree = 0 if neighb is None else len(neighb)

    def get_label(self):
        return self.label

    def get_attributs(self):
        return self.attributs

    def get_neighb(self):
        return self.neighb
    
    def get_degree(self):
        return self.degree
    
    def change_label(self, label):
        self.label = label

    def set_attributs(self, attributs):
        self.attributs = attributs

    def add_neighb(self, neighb):
        self.neighb.add(neighb)
        self.degree += 1

    def add_attributs(self, val):
        self.attributs.append(val)

    def remove_neighb(self, neighb):
        self.neighb.remove(neighb)
        self.degree -= 1