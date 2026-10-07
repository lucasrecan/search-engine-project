from math import sqrt
from itertools import combinations

import matplotlib.pyplot as plt

VECTEURS = {
    "chat": [1.1, 0, 0],
    "chien": [1.2, 0, 0],
    "voiture": [0, 1.1, 0],
    "vélo": [0, 1.2, 0],
    "avion": [0, 1.3, 0],
    "pomme": [0, 0, 1.1],
    "banane": [0, 0, 1.2],
    "carotte": [0, 0, 1.0],
    "cheval": [1.0, 0.25, 0],
    "croquettes": [0.75, 0, 0.75],
    "boeuf": [0.9, 0.15, 0.8],
    "cafard": [0.8, 0, 0],
    "food truck": [0.1, 0.9, 0.9],
    "bateau-restaurant": [0.1, 0.8, 0.8],
    "safari": [0.8, 0.7, 0.1],
    "ferme": [0.8, 0.1, 0.8],
    "pique-nique": [0.1, 0.2, 0.8],
}


def similarite_cosinus(vecteur_a: list[float], vecteur_b: list[float]) -> float:
    produit = sum(a * b for a, b in zip(vecteur_a, vecteur_b))
    norme_a = sqrt(sum(a * a for a in vecteur_a))
    norme_b = sqrt(sum(b * b for b in vecteur_b))
    return produit / (norme_a * norme_b)


def afficher_espace_3d() -> None:
    figure = plt.figure(figsize=(9, 7))
    axe = figure.add_subplot(111, projection="3d")
    couleurs = {
        "chat": "tab:blue",
        "chien": "tab:blue",
        "cheval": "tab:purple",
        "voiture": "tab:orange",
        "vélo": "tab:orange",
        "avion": "tab:orange",
        "pomme": "tab:green",
        "banane": "tab:green",
        "carotte": "tab:green",
        "croquettes": "tab:red",
        "boeuf": "tab:brown",
        "cafard": "tab:blue",
        "food truck": "tab:pink",
        "bateau-restaurant": "tab:pink",
        "safari": "tab:olive",
        "ferme": "tab:red",
        "pique-nique": "tab:purple",
    }

    for mot, vecteur in VECTEURS.items():
        couleur = couleurs[mot]
        x, y, z = vecteur
        axe.plot([0, x], [0, y], [0, z], color=couleur, alpha=0.45)
        axe.scatter(x, y, z, color=couleur, s=70)
        axe.text(x + 0.03, y + 0.03, z + 0.03, mot, color=couleur)

    axe.set_xlabel("Axe animaux")
    axe.set_ylabel("Axe transports")
    axe.set_zlabel("Axe nourriture")
    axe.set_title("Représentation manuelle de mots dans un espace 3D")
    axe.set_xlim(0, 1.4)
    axe.set_ylim(0, 1.4)
    axe.set_zlim(0, 1.4)
    axe.view_init(elev=22, azim=35)
    plt.tight_layout()
    plt.show()


def main() -> None:
    print("Vecteurs choisis manuellement :")
    for mot, vecteur in VECTEURS.items():
        print(f"  {mot:8} -> {vecteur}")

    similarites = [
        (similarite_cosinus(VECTEURS[mot_a], VECTEURS[mot_b]), mot_a, mot_b)
        for mot_a, mot_b in combinations(VECTEURS, 2)
    ]

    print("\nPaires les plus proches selon ces vecteurs :")
    for score, mot_a, mot_b in sorted(similarites, reverse=True)[:20]:
        print(f"  {mot_a} / {mot_b} : {score:.4f}")

    afficher_espace_3d()


if __name__ == "__main__":
    main()
