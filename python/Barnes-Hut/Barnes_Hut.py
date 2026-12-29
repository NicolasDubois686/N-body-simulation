
""" https://arborjs.org/docs/barnes-hut """
""" https://jheer.github.io/barnes-hut/ """

# Structure d'un objet
    # id
    # masse
    # coordonées
    # vitesse
    # résultante des forces

# Structure de l'arbre
    # Coordonnées du centre du cube
    # Longueur des côtés
    # Masse de l'espace
    # Centre de gravité
    # Particule (None si vide ou noeud interne)
    # Enfant (None pour une feuille, liste de 8 noeuds sinon)
    
# initialisation de l'arbre : la racine
    # Créer un noeud vide dont le cube contient toutes les objets (avec une marge)
    # paramère :
        # l_objet : la liste des objets initialisés
        # marge = 1e-2 : marge sur les bords par rapport aux positions initiales des particules
    # Extraction des positions des objets
    # Récupération du mini et du maxi selon toutes les directions
    # Calcul du centre 
    # Calcul de la longueur des côtés (en ajoutant la marge !)
    # return Node qui contient ces caractéristique   

# Sub-division de l'espace
    # paramètres :
        # Node : un noeud à subdiviser
    # Calcul de la nouvelle longueur du côté
    # Liste qui contiendra les différents enfants stockés dans le Node donné en arg
    # Répeter 8 fois
        # Calcul d'un centre
        # Créer un Node qui contient les caractéristiques de centre et de taille
        # Ajouter à la liste

# test si la particule est dans le Node

# Construction de l'arbre
    # Si le noeud X est vide
        # Mettre l'objet dans ce noeud   
    # Sinon    
        # Si le noeud X est externe
            # Scinder le cube en 8 cubes égaux
            # Créer les 8 nouveaux noeuds
            # Ajouter les 2 objets dans le le bon noeud récursivement
        # Si le noeud est interne 
            # Pour chaque fils
                # Si objet dans fils
                    # Appel récursif de cette fonction dans ce nouveau noeud
  
# Calculer les masses et les centres de masse par un algorithme de parcours en 
    # Parcours en profondeur post ordre
    # Si feuille :
        # Centre de masse = position objet
        # Masse noeud = masse objet
        # Fin de l'appel de la fonction
    # Masse noeud = 0
    # Pour chaque fils du noeud :
        # appel récursif pour calculer le centre de masse et la masse du noeud fils
        # Masse noeud += masse fils
    # centre de masse = barycentre des centres de masse
     
# Calcul des forces opérant sur un objet
    # Si le noeud continent une particule dont l'id n'est pas celle de l'objet étduié
        # Si le noeud actuel est une feuille 
            # Ajouter la force à la résultante
            # return pour arrêter
        # s : largeure du noeud analysé
        # d : distance entre l'objet et le centre de gravité du noeud
        # Si s/d < theta
            # Considérer ce noeud interne comme une feuille et ajouter directement la force calculée à partir du centre de masse et de la masse
            # return pour arrêter
        # Relancer l'algorithme récursivement sur chacun des 8 noeud fils

