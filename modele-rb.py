from modules.modele import modele
import graphviz
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
from math import sqrt

def afficher(modele, fichier="graphe", moteur="sfdp", palette = 'plasma'):
        '''
        g : graph ; le graphe à afficher
        fichier : str ; nom du fichier de sortie (sans extension)
        moteur : str ; algorithme de placement ("sfdp", "neato", "fdp")
        '''
        dot = graphviz.Graph(engine=moteur, format="png")
        dot.attr(overlap="false", outputorder="edgesfirst")
        dot.attr("node", shape="circle", label="", style="filled", fixedsize="true")
        dot.attr("edge", color="gray70")

        W = modele.get_poids()
        g = modele.get_graph()
        cmap = plt.get_cmap(palette)

        for v in g.get_nodes():
            taille = 0.05 + 0.1 * sqrt(v.get_degree())
            if g.type_graph == 'rouge_bleu':
                c = v.get_color()
                dot.node(v.get_label(), width=str(taille), height=str(taille),
                    fillcolor=c, color=c)
            elif g.type_graph == 'vector_graph':
                X = v.get_attributs()
                val = np.dot(X, W)
                c = mcolors.to_hex(cmap(val))
                dot.node(v.get_label(), width=str(taille), height=str(taille),
                        fillcolor=c, color=c )

        for a, b in g.get_edges():
            dot.edge(a.get_label(), b.get_label())

        dot.render(fichier, view=True, cleanup=True)

new_modele = modele(type_graph='vector_graph', nb_attributs=5)
new_modele.attachement_pref(50, 0.5, 0.2)
afficher(new_modele)
