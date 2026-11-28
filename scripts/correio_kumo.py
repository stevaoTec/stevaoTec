"""Atualiza apenas o bilhete do guia com a revisão mais recente dos projetos públicos."""

import json
import re
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo


ROOT = Path(__file__).resolve().parents[1]
PROJECTS = {
    "japan": "Japan · Yūgen",
    "lume-studio": "Lume Studio",
}
START = "<!-- kumo:correio:inicio -->"
END = "<!-- kumo:correio:fim -->"


def public_head(repo):
    # A consulta anônima deixa somente repositórios públicos visíveis ao guia.
    url = f"https://api.github.com/repos/stevaoTec/{repo}/commits?per_page=1"
    request = Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "stevaoTec-profile"})
    try:
        with urlopen(request, timeout=12) as response:
            commits = json.load(response)
    except HTTPError as error:
        if error.code in (404, 409, 410, 451):
            return None
        raise
    if not commits:
        return None
    head = commits[0]
    sha = head["sha"]
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Revisão sem identificador válido")
    when = datetime.fromisoformat(head["commit"]["committer"]["date"].replace("Z", "+00:00"))
    if when.utcoffset() is None:
        raise ValueError("Revisão sem fuso horário")
    return (when, repo, sha)


def recommendation(heads):
    if not heads:
        return "As próximas revisões públicas de Japan e Lume Studio aparecerão aqui quando estiverem disponíveis."
    when, repo, sha = max(heads)
    local = when.astimezone(ZoneInfo("America/Sao_Paulo"))
    link = f"https://github.com/stevaoTec/{repo}/commit/{sha}"
    return (
        f"Encontrei a revisão mais recente em **{PROJECTS[repo]}**, "
        f"em {local:%d/%m/%Y} às {local:%Hh%M} (Brasília). [Ver o que mudou]({link})"
    )


def replace_note(readme, note):
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("O README precisa de um único par de marcadores do correio")
    before, rest = readme.split(START)
    if END not in rest:
        raise ValueError("Ordem inválida dos marcadores do correio")
    _, after = rest.split(END)
    return f"{before}{START}\n\n{note}\n\n{END}{after}"


def main():
    path = ROOT / "README.md"
    original = path.read_text(encoding="utf-8")
    try:
        heads = [public_head(repo) for repo in PROJECTS]
    except (URLError, OSError, ValueError, KeyError, TypeError, IndexError) as error:
        print(f"Consulta pública interrompida ({type(error).__name__}). O bilhete datado anterior fica disponível.")
        return
    available = [head for head in heads if head is not None]
    print(f"Consulta concluída. Projetos públicos com revisão disponível: {len(available)} de {len(PROJECTS)}.")
    updated = replace_note(original, recommendation(available))
    if updated != original:
        path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
