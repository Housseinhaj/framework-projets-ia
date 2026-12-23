#!/usr/bin/env python3
"""Crée les fiches projet/ dans le dossier d'un projet existant, sans rien écraser."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


SOURCE = Path(__file__).resolve().parents[1]


def dans_le_framework(chemin: Path) -> bool:
    return chemin == SOURCE or SOURCE in chemin.parents


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dossier", type=Path, help="Dossier du projet ; il doit exister, hors du framework")
    parser.add_argument("--dry-run", action="store_true", help="Afficher l'action sans écrire")
    args = parser.parse_args()

    projet = args.dossier.expanduser().resolve()
    if not projet.is_dir():
        parser.error(f"Dossier de projet introuvable : {projet}")
    fiches = projet / "projet"
    if fiches.is_symlink():
        parser.error(f"projet/ est un lien vers un autre emplacement : {fiches}")
    if fiches.exists() and not fiches.is_dir():
        parser.error(f"projet existe mais n'est pas un dossier : {fiches}")
    if dans_le_framework(projet) or dans_le_framework(fiches.resolve()):
        parser.error("Les fiches d'un projet ne s'écrivent jamais dans le framework")

    print(f"Dossier du projet : {projet}")
    if not args.dry_run:
        fiches.mkdir(exist_ok=True)
    for modele in sorted((SOURCE / "modele-projet").glob("*.md")):
        fiche = fiches / modele.name
        if fiche.exists() or fiche.is_symlink():
            print(f"Conservé : projet/{fiche.name}")
            continue
        if not args.dry_run:
            with fiche.open("xb") as sortie:
                sortie.write(modele.read_bytes())
        print(f"{'À créer' if args.dry_run else 'Créé'} : projet/{fiche.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
