#!/usr/bin/env python3
"""Fiche publique de chaque dépôt (description, site, sujets) : depots.json fait foi.

    python3 scripts/depots.py             compare GitHub à depots.json, échoue en cas d'écart
    python3 scripts/depots.py --fichier   vérifie seulement depots.json, sans réseau
    python3 scripts/depots.py --appliquer écrit depots.json sur GitHub (droits d'administration)

Utilise la commande gh.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ORG = "nidobyte-fr"
REPOS = json.loads((Path(__file__).resolve().parents[1] / "depots.json").read_text(encoding="utf-8"))


def gh(*args: str, body: dict | None = None) -> str:
    command = ["gh", "api", *args] + (["--input", "-"] if body is not None else [])
    return subprocess.run(command, input=json.dumps(body) if body is not None else None,
                          capture_output=True, text=True, check=True).stdout


def file_gaps() -> list[str]:
    gaps = []
    for name, want in REPOS.items():
        if not 20 <= len(want["description"]) <= 160:
            gaps.append(f"{name} : description de {len(want['description'])} caractères (20 à 160)")
        if "—" in want["description"]:
            gaps.append(f"{name} : tiret cadratin dans la description")
        if not re.match(r"https://([a-z-]+\.)?nidobyte\.fr(/|$)", want["homepage"]):
            gaps.append(f"{name} : le site doit être une page de nidobyte.fr")
        gaps += [f"{name} : sujet « {t} » refusé par GitHub" for t in want["topics"] if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,49}", t)]
    return gaps


def github_gaps() -> list[str]:
    gaps = []
    public = json.loads(gh(f"orgs/{ORG}/repos?type=public&per_page=100"))
    for repo in public:
        name = repo["name"]
        want = REPOS.get(name)
        if want is None:
            gaps.append(f"{name} : dépôt public absent de depots.json")
            continue
        if repo["archived"]:
            continue
        for field, label in (("description", "description"), ("homepage", "site")):
            if (repo[field] or "") != want[field]:
                gaps.append(f"{name} : {label} différente de depots.json")
        if sorted(repo["topics"]) != sorted(want["topics"]):
            gaps.append(f"{name} : sujets différents de depots.json")
        if want["readme"]:
            readme = gh(f"repos/{ORG}/{name}/readme", "-H", "Accept: application/vnd.github.raw")
            gaps += [f"{name} : lien {url} absent du README" for url in want["readme"] if url not in readme]
    gaps += [f"{name} : dans depots.json, mais pas public sur GitHub" for name in REPOS if name not in {r["name"] for r in public}]
    return gaps


def apply() -> None:
    for name, want in REPOS.items():
        gh("-X", "PATCH", f"repos/{ORG}/{name}", body={k: want[k] for k in ("description", "homepage")})
        gh("-X", "PUT", f"repos/{ORG}/{name}/topics", body={"names": want["topics"]})
        print(f"{name} : à jour")


def main() -> int:
    gaps = file_gaps()
    if not gaps and "--appliquer" in sys.argv:
        apply()
        return 0
    if not gaps and "--fichier" not in sys.argv:
        gaps = github_gaps()
    for gap in gaps:
        print(f"::error::{gap}")
    print(f"{len(gaps)} écart(s)" if gaps else "dépôts conformes")
    return 1 if gaps else 0


if __name__ == "__main__":
    sys.exit(main())
