from math import sqrt
from itertools import combinations

import plotly.graph_objects as go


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

COULEURS = {
    "chat": "#1f77b4",
    "chien": "#1f77b4",
    "cheval": "#9467bd",
    "voiture": "#ff7f0e",
    "vélo": "#ff7f0e",
    "avion": "#ff7f0e",
    "pomme": "#2ca02c",
    "banane": "#2ca02c",
    "carotte": "#2ca02c",
    "croquettes": "#d62728",
    "boeuf": "#8c564b",
    "cafard": "#1f77b4",
    "food truck": "#e377c2",
    "bateau-restaurant": "#e377c2",
    "safari": "#bcbd22",
    "ferme": "#d62728",
    "pique-nique": "#9467bd",
}


def similarite_cosinus(vecteur_a: list[float], vecteur_b: list[float]) -> float:
    produit = sum(a * b for a, b in zip(vecteur_a, vecteur_b))
    norme_a = sqrt(sum(a * a for a in vecteur_a))
    norme_b = sqrt(sum(b * b for b in vecteur_b))
    return produit / (norme_a * norme_b)


def afficher_espace_3d() -> None:
    figure = go.Figure()

    for mot, vecteur in VECTEURS.items():
        couleur = COULEURS[mot]
        x, y, z = vecteur

        figure.add_trace(
            go.Scatter3d(
                x=[0, x],
                y=[0, y],
                z=[0, z],
                mode="lines+markers+text",
                line=dict(color=couleur, width=4),
                marker=dict(size=[0, 6], color=couleur),
                text=["", mot],
                textposition="top center",
                textfont=dict(color=couleur, size=11),
                showlegend=False,
                hovertemplate=f"{mot}<br>(%{{x:.2f}}, %{{y:.2f}}, %{{z:.2f}})<extra></extra>",
            )
        )

    figure.update_layout(
        title="Représentation manuelle de mots dans un espace 3D",
        scene=dict(
            xaxis=dict(title="Axe animaux", range=[0, 1.4]),
            yaxis=dict(title="Axe transports", range=[0, 1.4]),
            zaxis=dict(title="Axe nourriture", range=[0, 1.4]),
            aspectmode="cube",  # même échelle sur les 3 axes
            camera=dict(eye=dict(x=1.6, y=1.2, z=0.7)),
        ),
        margin=dict(l=0, r=0, t=50, b=0),
    )

    figure.write_html("vecteurs_3d.html", auto_open=True)
    print("\nVisualisation 3D enregistrée dans 'vecteurs_3d.html'")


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
