"""Gera todas as imagens do README a partir do perfil.json.

  python scripts/gerar.py                     busca os dados no GitHub (precisa do GITHUB_TOKEN)
  python scripts/gerar.py --dados dados.json  usa um arquivo de dados salvo
Instale antes:  pip install fonttools
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.request

import pecas
from desenho import PERFIL, RAIZ

SAIDA = RAIZ / "saida"
CONSULTA = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount}}}}}}"""


def busca_github():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": CONSULTA, "variables": {"u": PERFIL["usuario"]}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": PERFIL["usuario"]},
    )
    for tentativa in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                dados = json.load(resp)
            break
        except OSError:
            if tentativa == 2:
                raise
            time.sleep(5)
    if dados.get("errors"):
        raise SystemExit(f"O GitHub respondeu com erro: {dados['errors']}")
    cal = dados["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return {
        "total": cal["totalContributions"],
        "semanas": [[[d["date"], d["contributionCount"]] for d in s["contributionDays"]] for s in cal["weeks"]],
    }


def main():
    if "--dados" in sys.argv:
        dados = json.loads(open(sys.argv[sys.argv.index("--dados") + 1], encoding="utf-8").read())
    else:
        dados = busca_github()
    agora = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3)))
    arquivos = {"cabecalho.svg": pecas.cabecalho(), "fluxo.svg": pecas.fluxo(), "teclado.svg": pecas.teclado()}
    arquivos |= {f'bloco-{p["id"]}.svg': pecas.cartao(p, i) for i, p in enumerate(PERFIL["projetos"])}
    arquivos["painel.svg"] = pecas.painel(dados["total"], dados["semanas"], agora)
    dados |= {"atualizado": agora.isoformat(timespec="minutes"), "resumo": pecas.resumo(dados["total"], dados["semanas"]), "faixas": PERFIL["painel"]["faixas"]}
    arquivos["dados.json"] = json.dumps(dados, ensure_ascii=False)
    SAIDA.mkdir(exist_ok=True)
    for nome, conteudo in arquivos.items():
        (SAIDA / nome).write_text(conteudo, encoding="utf-8", newline="\n")
        print("ok", nome, f"{len(conteudo) // 1024} KB")


if __name__ == "__main__":
    main()
