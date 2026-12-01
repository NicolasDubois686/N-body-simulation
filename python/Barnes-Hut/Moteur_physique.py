
# Variables globales
    # Constante gravitationnelle 
    # Softenning

# Calcul une force entre deux objets
    # Calcul du vecteur directeur
    # Normalisation du vecteur
    # Calcul de la norme de la force
    
""" https://cvarin.github.io/CSci-Survival-Guide/leapfrog.html """
# Initialisation de l'algo leap frog
    # Calculer toutes les forces dans l'état initial F_0
    # v_(-1/2) = v_0 - (Delta_t / 2) * F_0 / m

# Intgration numérique par méthode du leapfrog
    # F_n est déjà calculé !
    # Pour chaque direction (x, y, z)
        # v_(n+1/2) = Delta_t * F_n / m + v_(n-1/2)
        # x_(n+1) = x_n + v_(n+1/2) * Delta_t