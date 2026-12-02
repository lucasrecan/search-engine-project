# Benchmark Section 4 - Qualité de la recherche

- **Corpus :** 58 documents
- **Top-k :** 5 résultats par requête
- **Méthodes :** Recherche sémantique (`nomic-embed-text` + similarité cosinus) vs. Recherche lexicale (mots en commun)

---

## Tableau récapitulatif

| ID | Catégorie | Top-1 SEM | Top-1 LEX | 1er pertinent SEM | 1er pertinent LEX | Trouvés SEM | Trouvés LEX | Score top-1 SEM |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Q1 | Mots-clés exacts | ✅ | ✅ | Rang 1 | Rang 1 | 1/1 | 1/1 | 0.8287 |
| Q2 | Reformulation par synonymes | ❌ | ❌ | Absent | Absent | 0/1 | 0/1 | 0.6676 |
| Q3 | Même idée, mots très différents | ✅ | ❌ | Rang 1 | Absent | 1/2 | 0/2 | 0.6539 |
| Q4 | Hors corpus | - | - | - | - | - | - | 0.6167 |
| Q5 | Requête ambiguë (polysémie) | ✅ | ✅ | Rang 1 | Rang 1 | 2/3 | 3/3 | 0.6614 |

---

## Q1 - Mots-clés exacts

**Requête :** *base de données NoSQL orientée documents au format JSON*

**Documents attendus (primaires) :** [7]

> Les mots-clés du document MongoDB sont repris tels quels.

| Rang | Sémantique [idx] | Score | ✓ | Lexicale [idx] | Mots | ✓ |
|:---:|---|:---:|:---:|---|:---:|:---:|
| 1 | [7] MongoDB est une base de données NoSQL orientée document… | 0.8287 | ✅ | [7] MongoDB est une base de données NoSQL orientée document… | 8 | ✅ |
| 2 | [9] SQLite est une base de données relationnelle légère qui… | 0.6759 | 🔶 | [51] En photographie numérique, un capteur convertit la lumi… | 3 |  |
| 3 | [8] Redis est une base de données en mémoire, souvent utili… | 0.6467 | 🔶 | [6] PostgreSQL est un système de gestion de base de données… | 3 | 🔶 |
| 4 | [19] GraphQL est un langage de requête pour les APIs qui per… | 0.6436 |  | [9] SQLite est une base de données relationnelle légère qui… | 3 | 🔶 |
| 5 | [4] Java est un langage orienté objet qui s'exécute sur la … | 0.6379 |  | [30] AWS (Amazon Web Services) est la principale plateforme … | 3 |  |

- **Sémantique :** Top-1 ✅ | 1er pertinent : Rang 1 | Score top-1 : 0.8287 | Temps : 4143.1 ms
- **Lexicale :** Top-1 ✅ | 1er pertinent : Rang 1 | Score top-1 : 8 mots | Temps : 0.9 ms

---

## Q2 - Reformulation par synonymes

**Requête :** *Technique qui rend un message incompréhensible sans le code secret permettant de le décoder*

**Documents attendus (primaires) :** [36]

> Aucun mot-clé du doc [36] n'apparaît : 'chiffrement/illisible/clé/déchiffrement' -> 'incompréhensible/code secret/décoder'.

| Rang | Sémantique [idx] | Score | ✓ | Lexicale [idx] | Mots | ✓ |
|:---:|---|:---:|:---:|---|:---:|:---:|
| 1 | [21] La récursivité est une technique de programmation où un… | 0.6676 |  | [49] Un vaccin prépare le système immunitaire à reconnaître … | 6 |  |
| 2 | [8] Redis est une base de données en mémoire, souvent utili… | 0.6662 |  | [57] Un orage se développe lorsqu'une atmosphère instable pe… | 4 |  |
| 3 | [2] Rust est un langage de programmation compilé qui garant… | 0.6659 |  | [51] En photographie numérique, un capteur convertit la lumi… | 4 |  |
| 4 | [25] Un algorithme est une suite finie et ordonnée d'instruc… | 0.6515 |  | [34] Le machine learning est un domaine de l'intelligence ar… | 4 |  |
| 5 | [24] La programmation asynchrone permet d'exécuter des opéra… | 0.6444 |  | [40] Les océans jouent un rôle majeur dans la régulation du … | 4 |  |

- **Sémantique :** Top-1 ❌ | 1er pertinent : Absent | Score top-1 : 0.6676 | Temps : 18.9 ms
- **Lexicale :** Top-1 ❌ | 1er pertinent : Absent | Score top-1 : 6 mots | Temps : 1.8 ms

---

## Q3 - Même idée, mots très différents

**Requête :** *Comment faire tourner mon logiciel partout de la même façon sans installer un OS complet ?*

**Documents attendus (primaires) :** [10, 12]

> Exprime le besoin de portabilité/isolation sans mentionner 'Docker', 'conteneur', 'dépendances' ni 'machine virtuelle'.

| Rang | Sémantique [idx] | Score | ✓ | Lexicale [idx] | Mots | ✓ |
|:---:|---|:---:|:---:|---|:---:|:---:|
| 1 | [12] Un conteneur est une unité légère et isolée qui embarqu… | 0.6539 | ✅ | [49] Un vaccin prépare le système immunitaire à reconnaître … | 4 |  |
| 2 | [25] Un algorithme est une suite finie et ordonnée d'instruc… | 0.6236 |  | [21] La récursivité est une technique de programmation où un… | 4 |  |
| 3 | [2] Rust est un langage de programmation compilé qui garant… | 0.6194 |  | [2] Rust est un langage de programmation compilé qui garant… | 4 |  |
| 4 | [33] Le serverless est un modèle d'exécution dans le cloud o… | 0.6184 |  | [52] La protection des données personnelles encadre la colle… | 3 |  |
| 5 | [28] Le CI/CD (intégration et déploiement continus) est une … | 0.6096 |  | [56] Les sports d'endurance sollicitent les systèmes cardiov… | 3 |  |

- **Sémantique :** Top-1 ✅ | 1er pertinent : Rang 1 | Score top-1 : 0.6539 | Temps : 22.7 ms
- **Lexicale :** Top-1 ❌ | 1er pertinent : Absent | Score top-1 : 4 mots | Temps : 1.5 ms

---

## Q4 - Hors corpus

**Requête :** *Quelles sont les règles du jeu d'échecs pour effectuer un roque ?*

**Documents attendus (primaires) :** []

> Aucun document du corpus ne parle d'échecs. Sert à observer le score max retourné quand rien n'est pertinent.

| Rang | Sémantique [idx] | Score | ✓ | Lexicale [idx] | Mots | ✓ |
|:---:|---|:---:|:---:|---|:---:|:---:|
| 1 | [56] Les sports d'endurance sollicitent les systèmes cardiov… | 0.6167 |  | [51] En photographie numérique, un capteur convertit la lumi… | 5 |  |
| 2 | [8] Redis est une base de données en mémoire, souvent utili… | 0.6115 |  | [46] Un volcan se forme lorsqu'un magma remonte vers la surf… | 5 |  |
| 3 | [45] L'économie circulaire cherche à limiter l'extraction de… | 0.5991 |  | [39] Une forêt est un écosystème complexe où les arbres, les… | 4 |  |
| 4 | [51] En photographie numérique, un capteur convertit la lumi… | 0.5983 |  | [42] L'architecture bioclimatique cherche à réduire les beso… | 4 |  |
| 5 | [52] La protection des données personnelles encadre la colle… | 0.5967 |  | [47] L'acoustique musicale étudie la production et la percep… | 4 |  |

- **Sémantique :** Top-1 - | 1er pertinent : - | Score top-1 : 0.6167 | Temps : 21.2 ms
- **Lexicale :** Top-1 - | 1er pertinent : - | Score top-1 : 5 mots | Temps : 1.0 ms

---

## Q5 - Requête ambiguë (polysémie)

**Requête :** *Comment concevoir une bonne architecture ?*

**Documents attendus (primaires) :** [26, 27, 42]

> Le mot 'architecture' est polysémique : architecture logicielle ([26], [27], [18]) et bâtiment ([42]).

| Rang | Sémantique [idx] | Score | ✓ | Lexicale [idx] | Mots | ✓ |
|:---:|---|:---:|:---:|---|:---:|:---:|
| 1 | [42] L'architecture bioclimatique cherche à réduire les beso… | 0.6614 | ✅ | [42] L'architecture bioclimatique cherche à réduire les beso… | 2 | ✅ |
| 2 | [27] Une architecture monolithique regroupe toutes les fonct… | 0.6296 | ✅ | [26] L'architecture microservices consiste à découper une ap… | 2 | ✅ |
| 3 | [8] Redis est une base de données en mémoire, souvent utili… | 0.5892 |  | [27] Une architecture monolithique regroupe toutes les fonct… | 2 | ✅ |
| 4 | [45] L'économie circulaire cherche à limiter l'extraction de… | 0.5877 |  | [54] L'hydrogène peut servir de vecteur énergétique pour sto… | 1 |  |
| 5 | [41] L'imprimerie à caractères mobiles a transformé la circu… | 0.5868 |  | [55] Le roman policier s'organise souvent autour d'une énigm… | 1 |  |

- **Sémantique :** Top-1 ✅ | 1er pertinent : Rang 1 | Score top-1 : 0.6614 | Temps : 53.8 ms
- **Lexicale :** Top-1 ✅ | 1er pertinent : Rang 1 | Score top-1 : 2 mots | Temps : 0.9 ms

---
