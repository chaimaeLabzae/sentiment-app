"""T5 : recherche des passages, sans appel au modèle de langage."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rag.retrieve import Retriever  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("tp", nargs="?", help="filtre facultatif : TP7, TP6...")
    parser.add_argument("-k", type=int, default=4)
    args = parser.parse_args()
    if args.k < 1:
        parser.error("k doit être positif")
    hits = Retriever().search(args.question, k=args.k, tp=args.tp)
    if not hits:
        print("Aucun passage trouvé.")
    for numero, hit in enumerate(hits, 1):
        print(f"{numero}. score={hit.score:.4f} | {hit.source} | {hit.section} | {hit.tp}")
        print(hit.texte[:300], "\n")


if __name__ == "__main__":
    main()
