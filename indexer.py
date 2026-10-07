import argparse
from pathlib import Path

import lib_embedding as lib
from documents import corpus


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Vectorise le corpus intégré ou des fichiers et dossiers."
    )
    parser.add_argument(
        "sources",
        nargs="*",
        help="fichiers à lire ou dossiers contenant des fichiers .txt",
    )
    parser.add_argument(
        "--cache",
        default="corpus.json",
        help="fichier JSON dans lequel sauvegarder le cache (défaut : corpus.json)",
    )
    args = parser.parse_args()

    sources = args.sources or corpus.corpus_brut
    for source in args.sources:
        if not Path(source).exists():
            parser.error(f"source introuvable : {source}")

    client = lib.OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    cache = lib.charger_cache(args.cache)
    cache = lib.indexer(client, sources, cache)
    lib.sauvegarder_cache(cache, args.cache)


if __name__ == "__main__":
    main()