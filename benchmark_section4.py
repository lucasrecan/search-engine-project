"""
Benchmark Section 4 - Évaluation de la qualité de la recherche
Exécute 5 requêtes (une par catégorie demandée) sur les deux moteurs
(sémantique et lexical) et sauvegarde les résultats dans results/.
"""

import json
import time
from openai import OpenAI
from lib_embedding import charger_cache, rechercher, recherche_lexicale


client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
cache = charger_cache("corpus.json")
textes = list(cache.keys())

# Mapping texte -> index pour retrouver facilement les documents attendus
texte_vers_idx = {t: i for i, t in enumerate(textes)}

K = 5

REQUETES = [
    {
        "id": "Q1",
        "categorie": "Mots-clés exacts",
        "requete": "base de données NoSQL orientée documents au format JSON",
        "attendus": [7],            # [7] MongoDB
        "secondaires": [6, 8, 9],   # autres bases de données
        "note": "Les mots-clés du document MongoDB sont repris tels quels."
    },
    {
        "id": "Q2",
        "categorie": "Reformulation par synonymes",
        "requete": "Technique qui rend un message incompréhensible sans le code secret permettant de le décoder",
        "attendus": [36],           # [36] Chiffrement
        "secondaires": [52],        # [52] Protection des données
        "note": "Aucun mot-clé du doc [36] n'apparaît : 'chiffrement/illisible/clé/déchiffrement' -> 'incompréhensible/code secret/décoder'."
    },
    {
        "id": "Q3",
        "categorie": "Même idée, mots très différents",
        "requete": "Comment faire tourner mon logiciel partout de la même façon sans installer un OS complet ?",
        "attendus": [10, 12],       # [10] Docker, [12] Conteneur
        "secondaires": [13],        # [13] Podman
        "note": "Exprime le besoin de portabilité/isolation sans mentionner 'Docker', 'conteneur', 'dépendances' ni 'machine virtuelle'."
    },
    {
        "id": "Q4",
        "categorie": "Hors corpus",
        "requete": "Quelles sont les règles du jeu d'échecs pour effectuer un roque ?",
        "attendus": [],             # aucun document pertinent
        "secondaires": [],
        "note": "Aucun document du corpus ne parle d'échecs. Sert à observer le score max retourné quand rien n'est pertinent."
    },
    {
        "id": "Q5",
        "categorie": "Requête ambiguë (polysémie)",
        "requete": "Comment concevoir une bonne architecture ?",
        "attendus": [26, 27, 42],   # [26] Microservices, [27] Monolithique, [42] Architecture bioclimatique
        "secondaires": [18],        # [18] REST
        "note": "Le mot 'architecture' est polysémique : architecture logicielle ([26], [27], [18]) et bâtiment ([42])."
    },
]


def evaluer_resultats(resultats: list[dict], attendus: list[int]) -> dict:
    """Vérifie simplement si les documents attendus sont trouvés et à quel rang."""
    attendus_set = set(attendus)
    rangs_trouves = [
        rang for rang, doc in enumerate(resultats, start=1)
        if texte_vers_idx.get(doc["texte"]) in attendus_set
    ]

    premier_rang = rangs_trouves[0] if rangs_trouves else None
    top1_ok = (premier_rang == 1) if attendus else None
    score_top1 = resultats[0]["score"] if resultats else None

    return {
        "top1_ok": top1_ok,
        "premier_rang": premier_rang,
        "nb_trouves": len(rangs_trouves),
        "nb_attendus": len(attendus),
        "score_top1": score_top1,
    }


print("=" * 70)
print("BENCHMARK SECTION 4 - QUALITÉ DE LA RECHERCHE")
print("=" * 70)
print(f"Corpus : {len(textes)} documents | k = {K}\n")

resultats_complets = []

for q in REQUETES:
    print(f"[{q['id']}] {q['categorie']}")
    print(f"    Requête : {q['requete']}")

    t0 = time.perf_counter()
    res_sem = rechercher(client, q["requete"], cache, k=K)
    dt_sem = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    res_lex = recherche_lexicale(q["requete"], cache, k=K)
    dt_lex = (time.perf_counter() - t0) * 1000

    eval_sem = evaluer_resultats(res_sem, q["attendus"])
    eval_lex = evaluer_resultats(res_lex, q["attendus"])

    attendus_set = set(q["attendus"])
    tous_attendus = set(q["attendus"] + q["secondaires"])

    for rang, doc in enumerate(res_sem, start=1):
        idx = texte_vers_idx.get(doc["texte"], "?")
        flag = "✓" if idx in attendus_set else ("~" if idx in tous_attendus else " ")
        print(f"    SEM [{rang}] [{idx:2}] {flag} {doc['score']:.4f}  {doc['texte'][:65]}...")

    print()
    for rang, doc in enumerate(res_lex, start=1):
        idx = texte_vers_idx.get(doc["texte"], "?")
        flag = "✓" if idx in attendus_set else ("~" if idx in tous_attendus else " ")
        print(f"    LEX [{rang}] [{idx:2}] {flag} {int(doc['score'])} mots  {doc['texte'][:65]}...")

    rang_sem_str = str(eval_sem["premier_rang"]) if eval_sem["premier_rang"] else "Non trouvé"
    rang_lex_str = str(eval_lex["premier_rang"]) if eval_lex["premier_rang"] else "Non trouvé"
    print(f"\n    Bilan -> SEM: rang={rang_sem_str}, trouvés={eval_sem['nb_trouves']}/{eval_sem['nb_attendus']}, {dt_sem:.1f} ms"
          f" | LEX: rang={rang_lex_str}, trouvés={eval_lex['nb_trouves']}/{eval_lex['nb_attendus']}, {dt_lex:.1f} ms\n")

    resultats_complets.append({
        "id": q["id"],
        "categorie": q["categorie"],
        "requete": q["requete"],
        "attendus_primaires": q["attendus"],
        "attendus_secondaires": q["secondaires"],
        "note": q["note"],
        "semantique": {
            "resultats": [
                {"rang": i + 1, "idx": texte_vers_idx.get(r["texte"]), "score": r["score"], "texte": r["texte"]}
                for i, r in enumerate(res_sem)
            ],
            **eval_sem,
            "latence_ms": dt_sem,
        },
        "lexicale": {
            "resultats": [
                {"rang": i + 1, "idx": texte_vers_idx.get(r["texte"]), "score": r["score"], "texte": r["texte"]}
                for i, r in enumerate(res_lex)
            ],
            **eval_lex,
            "latence_ms": dt_lex,
        },
    })


# Sauvegarde JSON
json_path = "results/benchmark_section4.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(resultats_complets, f, ensure_ascii=False, indent=2)
print(f"JSON sauvegardé -> {json_path}")


# Génération du rapport Markdown
def emoji_bool(val):
    if val is True:
        return "✅"
    if val is False:
        return "❌"
    return "-"


def fmt_rang(rang, attendus):
    if not attendus:
        return "-"
    return f"Rang {rang}" if rang else "Absent"


md_lines = [
    "# Benchmark Section 4 - Qualité de la recherche",
    "",
    f"- **Corpus :** {len(textes)} documents",
    f"- **Top-k :** {K} résultats par requête",
    "- **Méthodes :** Recherche sémantique (`nomic-embed-text` + similarité cosinus) vs. Recherche lexicale (mots en commun)",
    "",
    "---",
    "",
    "## Tableau récapitulatif",
    "",
    "| ID | Catégorie | Top-1 SEM | Top-1 LEX | 1er pertinent SEM | 1er pertinent LEX | Trouvés SEM | Trouvés LEX | Score top-1 SEM |",
    "|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|",
]

for r in resultats_complets:
    s = r["semantique"]
    l = r["lexicale"]
    att = r["attendus_primaires"]
    trouves_sem = f"{s['nb_trouves']}/{s['nb_attendus']}" if att else "-"
    trouves_lex = f"{l['nb_trouves']}/{l['nb_attendus']}" if att else "-"
    score_top1 = f"{s['score_top1']:.4f}" if s["score_top1"] is not None else "-"

    md_lines.append(
        f"| {r['id']} | {r['categorie']} "
        f"| {emoji_bool(s['top1_ok'])} "
        f"| {emoji_bool(l['top1_ok'])} "
        f"| {fmt_rang(s['premier_rang'], att)} "
        f"| {fmt_rang(l['premier_rang'], att)} "
        f"| {trouves_sem} "
        f"| {trouves_lex} "
        f"| {score_top1} |"
    )

md_lines += ["", "---", ""]

for r in resultats_complets:
    s = r["semantique"]
    l = r["lexicale"]
    att = r["attendus_primaires"]

    md_lines += [
        f"## {r['id']} - {r['categorie']}",
        "",
        f"**Requête :** *{r['requete']}*",
        "",
        f"**Documents attendus (primaires) :** {att}",
        "",
        f"> {r['note']}",
        "",
        "| Rang | Sémantique [idx] | Score | ✓ | Lexicale [idx] | Mots | ✓ |",
        "|:---:|---|:---:|:---:|---|:---:|:---:|",
    ]

    attendus_set = set(att)
    tous = set(att + r["attendus_secondaires"])
    max_rows = max(len(s["resultats"]), len(l["resultats"]))

    for i in range(max_rows):
        if i < len(s["resultats"]):
            sr = s["resultats"][i]
            s_flag = "✅" if sr["idx"] in attendus_set else ("🔶" if sr["idx"] in tous else "")
            s_cell = f"[{sr['idx']}] {sr['texte'][:55]}…"
            s_score = f"{sr['score']:.4f}"
        else:
            s_cell, s_score, s_flag = "-", "-", ""

        if i < len(l["resultats"]):
            lr = l["resultats"][i]
            l_flag = "✅" if lr["idx"] in attendus_set else ("🔶" if lr["idx"] in tous else "")
            l_cell = f"[{lr['idx']}] {lr['texte'][:55]}…"
            l_score = f"{int(lr['score'])}"
        else:
            l_cell, l_score, l_flag = "-", "-", ""

        md_lines.append(f"| {i + 1} | {s_cell} | {s_score} | {s_flag} | {l_cell} | {l_score} | {l_flag} |")

    lex_top1_str = f"{int(l['score_top1'])} mots" if l["score_top1"] is not None else "-"
    md_lines += [
        "",
        f"- **Sémantique :** Top-1 {emoji_bool(s['top1_ok'])} | 1er pertinent : {fmt_rang(s['premier_rang'], att)} | Score top-1 : {s['score_top1']:.4f} | Temps : {s['latence_ms']:.1f} ms",
        f"- **Lexicale :** Top-1 {emoji_bool(l['top1_ok'])} | 1er pertinent : {fmt_rang(l['premier_rang'], att)} | Score top-1 : {lex_top1_str} | Temps : {l['latence_ms']:.1f} ms",
        "",
        "---",
        "",
    ]

md_path = "results/benchmark_section4.md"
with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines))
print(f"Markdown sauvegardé -> {md_path}")
