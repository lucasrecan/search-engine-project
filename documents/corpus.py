corpus_brut = [
    # --- Langages de programmation ---
    "Python est un langage de programmation interprété, réputé pour sa syntaxe claire et sa large bibliothèque standard. Il est très utilisé en science des données et en intelligence artificielle.",
    "JavaScript est le langage de programmation du web. Il s'exécute dans les navigateurs et permet de rendre les pages web interactives.",
    "Rust est un langage de programmation compilé qui garantit la sécurité mémoire sans avoir recours à un ramasse-miettes. Il est apprécié pour la performance et la fiabilité.",
    "Go est un langage compilé créé par Google, conçu pour être simple et efficace pour la programmation concurrente.",
    "Java est un langage orienté objet qui s'exécute sur la machine virtuelle Java (JVM). Il est très répandu dans les applications d'entreprise.",
    "C est un langage de programmation bas niveau, souvent utilisé pour développer des systèmes d'exploitation et des logiciels embarqués.",
    
    # --- Bases de données ---
    "PostgreSQL est un système de gestion de base de données relationnelle, open source et réputé pour sa robustesse et sa conformité aux standards SQL.",
    "MongoDB est une base de données NoSQL orientée documents. Elle stocke les données au format BSON et est appréciée pour sa flexibilité de schéma.",
    "Redis est une base de données en mémoire, souvent utilisée comme cache ou comme courtier de messages pour sa rapidité exceptionnelle.",
    "SQLite est une base de données relationnelle légère qui ne nécessite pas de serveur. Elle est embarquée dans de nombreuses applications mobiles.",
    
    # --- Conteneurs et orchestration ---
    "Docker est une plateforme de conteneurisation qui permet d'empaqueter une application et ses dépendances dans un conteneur isolé.",
    "Kubernetes est un orchestrateur de conteneurs qui automatise le déploiement, la mise à l'échelle et la gestion des applications conteneurisées.",
    "Un conteneur est une unité légère et isolée qui embarque une application et toutes ses dépendances. Contrairement à une machine virtuelle, il partage le noyau du système hôte.",
    "Podman est une alternative à Docker qui permet d'exécuter des conteneurs sans démon, en mode rootless.",
    
    # --- Versioning et collaboration ---
    "Git est un système de contrôle de version décentralisé. Il permet de suivre les modifications du code source et de collaborer à plusieurs sur un projet.",
    "GitHub est une plateforme d'hébergement de dépôts Git, offrant des fonctionnalités de collaboration comme les pull requests et les issues.",
    "Une branche Git est une ligne de développement indépendante. Elle permet de travailler sur une fonctionnalité sans impacter la branche principale.",
    
    # --- Web et APIs ---
    "HTTP est le protocole de communication du web. Il définit comment les clients et les serveurs échangent des requêtes et des réponses.",
    "REST est un style d'architecture pour les APIs web, basé sur les ressources et les verbes HTTP (GET, POST, PUT, DELETE).",
    "GraphQL est un langage de requête pour les APIs qui permet aux clients de demander exactement les données dont ils ont besoin, en une seule requête.",
    "Un webhook est un mécanisme par lequel un serveur envoie des données à un autre serveur lorsqu'un événement se produit. C'est l'inverse d'une API interrogée par polling.",
    
    # --- Concepts fondamentaux ---
    "La récursivité est une technique de programmation où une fonction s'appelle elle-même pour résoudre un problème en le divisant en sous-problèmes plus petits.",
    "La programmation orientée objet (POO) est un paradigme qui organise le code autour d'objets, combinant données et comportements. Ses piliers sont l'encapsulation, l'héritage et le polymorphisme.",
    "La programmation fonctionnelle est un paradigme qui traite le calcul comme l'évaluation de fonctions mathématiques, en évitant les effets de bord et les états mutables.",
    "La programmation asynchrone permet d'exécuter des opérations longues (comme des requêtes réseau) sans bloquer le fil d'exécution principal.",
    "Un algorithme est une suite finie et ordonnée d'instructions permettant de résoudre un problème. Sa complexité est souvent exprimée en notation Big O.",
    
    # --- Architecture logicielle ---
    "L'architecture microservices consiste à découper une application en plusieurs services indépendants, chacun responsable d'une fonctionnalité précise et communiquant via des APIs.",
    "Une architecture monolithique regroupe toutes les fonctionnalités d'une application dans un seul déployable. Elle est plus simple à développer au début mais plus difficile à faire évoluer.",
    "Le CI/CD (intégration et déploiement continus) est une pratique qui automatise les tests et le déploiement du code à chaque modification.",
    "Le test-driven development (TDD) est une méthode de développement où l'on écrit d'abord les tests, puis le code qui les fait passer.",
    
    # --- Cloud et infrastructure ---
    "AWS (Amazon Web Services) est la principale plateforme de cloud computing, proposant des services de calcul, de stockage et de base de données à la demande.",
    "Un load balancer (répartiteur de charge) distribue le trafic entrant entre plusieurs serveurs afin d'éviter la surcharge d'une seule machine.",
    "Un CDN (réseau de distribution de contenu) est un ensemble de serveurs répartis géographiquement qui mettent en cache des contenus pour les servir plus rapidement aux utilisateurs.",
    "Le serverless est un modèle d'exécution dans le cloud où le fournisseur gère automatiquement l'infrastructure, et où l'on ne paie que le temps d'exécution du code.",
    
    # --- Intelligence artificielle ---
    "Le machine learning est un domaine de l'intelligence artificielle où les algorithmes apprennent à partir de données, sans être explicitement programmés pour chaque tâche.",
    "Un réseau de neurones artificiels est un modèle informatique inspiré du cerveau humain, composé de couches de neurones interconnectés.",
    
    # --- Sécurité ---
    "Le chiffrement est le processus de transformation d'une information en une forme illisible pour quiconque ne possède pas la clé de déchiffrement.",
    "L'authentification à deux facteurs (2FA) ajoute une couche de sécurité en exigeant, en plus du mot de passe, un second élément comme un code temporaire.",
]