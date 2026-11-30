# Fast N-body gravitational simulation with Barnes-Hut tree code

Simulation du problème à N corps gravitationnel, implémentée en six étapes :

| Étape | Langage | Algorithme             | État    |
|-------|---------|------------------------|---------|
| 1     | Python  | Naïf, O(N²)            | Terminé |
| 2     | Python  | Barnes-Hut, O(N log N) | À faire |
| 3     | C       | Naïf, O(N²)            | À faire |                
| 4     | C       | Barnes-Hut, O(N log N) | À faire |
| 5     | OCaml   | Naïf, O(N²)            | À faire |
| 4     | OCaml   | Barnes-Hut, O(N log N) | À faire |

## Aperçu
Aperçus obtenus avec l'implémentation naïve en python.

| Simulation | Diagnostics |
|---|---|
| ![Simulation](python/Naive_Algorithm/assets/naif_simulation_N10_dt0.05_eps0.5_a15_M10_README.gif) | ![Diagnostics](python/Naive_Algorithm/assets/naif_diagnostics_N10_dt0.05_eps0.5_a15_M10_README.gif) |

## Python

### Naive algorithm

Chaque interaction de paire est calculée individuellement. La force totale sur chaque
particule en est déduite (principe fondamental de la dynamique), puis la position suivante
est obtenue par intégration numérique.

#### Installation et lancement

```bash
pip install numpy pygame matplotlib imageio
cd python/Naive_Algorithm
python main.py
```

Touche `q` ou fermeture de la fenêtre pour arrêter la simulation. Les GIF sont
enregistrés dans `assets/`.

#### Modèle physique

**Force** : gravitation newtonienne avec adoucissement (softening) $\varepsilon$ pour éviter
la divergence lors des rencontres proches :

$$\vec F_{A \leftarrow B} = G\,m_A m_B \frac{\vec r_{AB}}{(\lVert\vec r_{AB}\rVert^2+\varepsilon^2)^{3/2}}$$

**Conditions initiales** : modèle de Plummer, profil de densité sphérique et isotrope très
utilisé en astrophysique :

$$\rho(r) = \frac{3M}{4 \pi a^3}\left(1+\frac{r^2}{a^2}\right)^{-5/2}$$

avec $M$ la masse totale, $r$ la distance au centre et $a$ le rayon de Plummer
(taille du cœur). Densité centrale finie $\rho(0) = \frac{3M}{4 \pi a^3}$, sans singularité,
et décroissance asymptotique en $\rho \propto r^{-5}$.
Les positions sont tirées par inversion de la fonction de répartition, les vitesses par
méthode de rejet sur $q = v / v_e$, et le système est recentré (centre de masse et
vitesse moyenne nuls).

**Intégrateur** : Leapfrog *kick-drift-kick* (symplectique, d'ordre 2) :

1. demi-kick : $v \leftarrow v + \tfrac{1}{2}\,a\,dt$
2. drift : $x \leftarrow x + v\,dt$
3. recalcul des forces
4. demi-kick

Étant symplectique, l'énergie totale oscille autour d'une valeur constante au lieu de dériver.

#### Structure

```
python/Naive_Algorithm/
├── initialisation.py          # Particle, n_body_system, init Plummer
├── moteur_physique.py         # Calcul des forces (vectorisé numpy)
├── integrateur_numerique.py   # Leapfrog (kick / drift)
├── diagnostics.py             # K, U, E, P, L, centre de masse, virial
├── affichage_simulation.py    # Caméra 3D + rendu pygame
├── affichage_diagnostics.py   # Tracé temps réel matplotlib
├── makegif.py                 # Capture et export GIF
└── main.py                    # Boucle principale
```

#### Diagnostics

Le suivi en temps réel permet de valider la simulation :

- **Énergie** $E = K + U$ : doit rester bornée et oscillante
- **Impulsion** $\vec P$ et **centre de masse** : nuls à la précision machine
- **Moment cinétique** $\vec L$ : conservé
- **Virial** $2K/|U|$ : tend vers ~1 à l'équilibre

#### Complexité & Performances

##### Complexité temporelle
O(N²) par pas de temps : N(N−1)/2 paires.

##### Complexité spatiale
O(N) pour les particules, mais l'implémentation vectorisée construit un tableau
`diff` de taille N×N×3, soit O(N²) en mémoire.

| N | ms / pas |
|---|---|
| 10 | <à mesurer> |
| 100 | <à mesurer> |
| 1000 | <à mesurer> |

### Barnes-Hut algorithm

*À venir.*

## Sources
- https://idl.uw.edu/living-papers-paper/barnes-hut/
- https://www.cs.princeton.edu/courses/archive/fall03/cs126/assignments/barnes-hut.html
- https://people.engr.tamu.edu/sueda/courses/CSCE489/2020F/projects/Liam_Bessell/index.html
- https://dev.realworldocaml.org/
- https://en.wikipedia.org/wiki/Plummer_model
- https://patterns.eecs.berkeley.edu/?page_id=193