"""Gera as imagens do README de perfil.

  assets/cabecalho.svg    nome e cartas
  assets/carta-*.svg      uma carta por projeto do projetos.json
  assets/atividade.svg    contribuições dos últimos 12 meses (precisa do GITHUB_TOKEN)

Uso local:  pip install fonttools
            python scripts/gerar.py
"""
import datetime as dt
import json
import os
import urllib.request
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

RAIZ = Path(__file__).resolve().parent.parent
ASSETS = RAIZ / "assets"
USUARIO = os.environ.get("USUARIO", "sergioferreiira")

TINTA = "#10303A"
MESA = "#17434F"
PAPEL = "#F6F4EC"
SUAVE = "#4C666D"


# ---------- texto vira desenho, então aparece igual em qualquer aparelho ----------
class Fonte:
    def __init__(self, arquivo):
        self.f = TTFont(RAIZ / "scripts" / "fontes" / arquivo)
        self.mapa = self.f.getBestCmap()
        self.glifos = self.f.getGlyphSet()
        self.upm = self.f["head"].unitsPerEm

    def largura(self, texto, tam):
        return sum(self.glifos[self._g(c)].width for c in texto) * tam / self.upm

    def _g(self, c):
        return self.mapa.get(ord(c), ".notdef")

    def desenha(self, texto, x, y, tam, cor, ancora="inicio"):
        if ancora == "fim":
            x -= self.largura(texto, tam)
        e = tam / self.upm
        pena = SVGPathPen(self.glifos, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
        for c in texto:
            g = self.glifos[self._g(c)]
            g.draw(TransformPen(pena, (e, 0, 0, -e, x, y)))
            x += g.width * e
        return f'<path fill="{cor}" d="{pena.getCommands()}"/>'

    def quebra(self, texto, tam, maximo):
        linhas, atual = [], ""
        for p in texto.split():
            teste = f"{atual} {p}".strip()
            if atual and self.largura(teste, tam) > maximo:
                linhas.append(atual)
                atual = p
            else:
                atual = teste
        return linhas + [atual]


TITULO = Fonte("titulo.ttf")
TEXTO = Fonte("texto.ttf")
FORTE = Fonte("texto-forte.ttf")


def r(x, y, w, h, cor, raio=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{raio}" fill="{cor}" {extra}/>'


def escapa(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def svg(w, h, corpo, titulo, css=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f"<title>{escapa(titulo)}</title>"
        f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
        f"{corpo}</svg>\n"
    )


# ---------- desenhos (área de 284 x 176) ----------
def arte_estande(c):
    s = r(52, 78, 8, 82, TINTA) + r(224, 78, 8, 82, TINTA) + r(40, 120, 204, 46, TINTA, 4)
    for i in range(6):
        s += f'<path d="M{46+i*32} 36h32v36a16 16 0 0 1-32 0z" fill="{PAPEL if i % 2 else TINTA}"/>'
    for i, a in enumerate((-8, 0, 8)):
        s += f'<g transform="translate({112+i*30} 128) rotate({a})">{r(-11, -28, 22, 32, PAPEL, 3)}{r(-7, -24, 14, 13, c, 1)}</g>'
    return s


def arte_scanner(c):
    s = ""
    for i in range(4):
        s += r(100 + i * 5, 18 + i * 5, 68, 94, PAPEL, 6, f'stroke="{TINTA}" stroke-width="3"')
    s += r(125, 43, 48, 34, c, 2) + r(125, 84, 48, 5, TINTA, 2)
    s += f'<path d="M50 104h184l14 54a8 8 0 0 1-8 10H44a8 8 0 0 1-8-10z" fill="{TINTA}"/>'
    s += r(72, 114, 140, 7, PAPEL, 3, 'class="luz"') + f'<circle cx="222" cy="148" r="6" fill="{c}"/>'
    return s


def arte_nota(c):
    s = f'<path d="M82 16h120v140l-12-9-12 9-12-9-12 9-12-9-12 9-12-9-12 9-12-9-12 9z" fill="{PAPEL}" stroke="{TINTA}" stroke-width="4" stroke-linejoin="round"/>'
    x = 98
    for w in (4, 2, 6, 2, 3, 7, 2, 4, 2, 6, 3, 2, 5, 2):
        s += r(x, 32, w, 34, TINTA)
        x += w + 3
    for i, w in enumerate((46, 58, 38)):
        s += r(98, 82 + i * 18, w, 6, TINTA, 3) + r(168, 82 + i * 18, 18, 6, c, 3)
    return s


def arte_barras(c):
    s = r(40, 152, 204, 6, TINTA, 3)
    for i, h in enumerate((34, 52, 44, 78, 112)):
        s += r(50 + i * 38, 152 - h, 28, h, TINTA if i < 4 else PAPEL, 3, f'stroke="{TINTA}" stroke-width="4"')
    return s + f'<path d="M50 92 L98 70 L134 80 L176 42" fill="none" stroke="{PAPEL}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'


def arte_chaves(c):
    s = r(50, 22, 184, 134, TINTA, 10)
    for i, ligado in enumerate((1, 0, 1)):
        y = 44 + i * 34
        s += r(68, y + 4, (78, 60, 70)[i], 9, PAPEL, 4)
        s += r(176, y - 2, 40, 22, c if ligado else SUAVE, 11)
        s += f'<circle cx="{205 if ligado else 187}" cy="{y+9}" r="8" fill="{PAPEL}"/>'
    return s


def arte_cidade(c):
    s = ""
    for x, w, h in ((34, 40, 66), (78, 34, 98), (116, 46, 54), (166, 36, 84), (206, 44, 60)):
        s += r(x, 168 - h, w, h, TINTA, 2)
        for a in range(2):
            for b in range(max(1, int(h // 26))):
                s += r(x + 8 + a * (w - 24), 178 - h + b * 22, 8, 10, c if (a + b) % 2 else PAPEL)
    s += f'<path d="M126 20h104a10 10 0 0 1 10 10v28a10 10 0 0 1-10 10h-70l-18 16v-16h-16a10 10 0 0 1-10-10V30a10 10 0 0 1 10-10z" fill="{PAPEL}" stroke="{TINTA}" stroke-width="4"/>'
    return s + TITULO.desenha("Hello!", 139, 53, 26, TINTA)


ARTES = {k[5:]: v for k, v in globals().items() if k.startswith("arte_")}


# ---------- carta de projeto ----------
def carta(p):
    c = p["cor"]
    s = r(0, 0, 300, 420, TINTA, 20) + r(8, 8, 284, 404, PAPEL, 13)
    s += f'<path d="M8 184V21A13 13 0 0 1 21 8H279A13 13 0 0 1 292 21V184z" fill="{c}"/>'
    s += f'<g transform="translate(8 8)">{ARTES[p["arte"]](c)}</g>' + r(8, 184, 284, 4, TINTA)
    s += TITULO.desenha(p["nome"], 24, 224, 29, TINTA)
    s += FORTE.desenha(p["tipo"], 24, 247, 15.5, SUAVE)
    for i, linha in enumerate(TEXTO.quebra(p["texto"], 17.5, 252)):
        s += TEXTO.desenha(linha, 24, 280 + i * 23, 17.5, TINTA)
    s += r(24, 367, 252, 2, TINTA, 0, 'opacity=".16"')
    s += FORTE.desenha(p["status"], 24, 393, 14.5, TINTA)
    s += TEXTO.desenha(p["tecnologia"], 276, 393, 14.5, SUAVE, "fim")
    css = "@keyframes luz{50%{opacity:.25}}.luz{animation:luz 2.4s ease-in-out infinite}" if p["arte"] == "scanner" else ""
    return svg(300, 420, s, f'{p["nome"]}: {p["texto"]}', css)


# ---------- cabeçalho ----------
def cabecalho(projetos):
    s = r(0, 0, 1200, 420, TINTA, 28) + r(14, 14, 1172, 392, MESA, 18)
    s += TITULO.desenha("Sergio", 64, 150, 114, PAPEL) + TITULO.desenha("Ferreira", 64, 254, 114, PAPEL)
    s += TEXTO.desenha("Software para lojas", 68, 322, 40, "#CFE3E0")
    s += TEXTO.desenha("de card game", 68, 368, 40, "#CFE3E0")
    n, css = len(projetos), "@keyframes sai{from{transform:translate(0,420px) rotate(0deg)}}"
    for i, p in enumerate(projetos):
        ang = (i - (n - 1) / 2) * 11.5
        css += f".c{i}{{transform:rotate({ang:.1f}deg);animation:sai .8s cubic-bezier(.2,.8,.2,1) {i*.11:.2f}s backwards}}"
        s += (
            f'<g transform="translate(890 566)"><g class="c{i}"><g transform="translate(-82 -462)">'
            + r(0, 0, 164, 230, TINTA, 13) + r(6, 6, 152, 218, p["cor"], 9)
            + f'<g transform="translate(5 50) scale(.54)">{ARTES[p["arte"]](p["cor"])}</g>'
            + r(18, 176, 92, 9, TINTA, 4) + r(18, 194, 60, 9, TINTA, 4, 'opacity=".5"') + "</g></g></g>"
        )
    corpo = f'<clipPath id="m"><rect width="1200" height="420" rx="28"/></clipPath><g clip-path="url(#m)">{s}</g>'
    return svg(1200, 420, corpo, "Sergio Ferreira, software para lojas de card game", css)


# ---------- painel de atividade ----------
CONSULTA = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount}}}}}}"""


def busca_dias(token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": CONSULTA, "variables": {"u": USUARIO}}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": USUARIO},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        dados = json.load(resp)
    if dados.get("errors"):
        raise SystemExit(f"GitHub respondeu com erro: {dados['errors']}")
    cal = dados["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return cal["totalContributions"], [
        [(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in cal["weeks"]
    ]


MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()


def atividade(total, semanas):
    dias = [d for s in semanas for d in s]
    corte = (dt.date.fromisoformat(dias[-1][0]) - dt.timedelta(days=29)).isoformat()
    recentes = sum(n for d, n in dias if d >= corte)
    ativos = sum(1 for _, n in dias if n)
    s = r(0, 0, 1200, 400, TINTA, 28) + r(14, 14, 1172, 372, MESA, 18)
    for i, (num, rot) in enumerate(((total, "contribuições em 12 meses"), (recentes, "nos últimos 30 dias"), (ativos, "dias com contribuição"))):
        y = 100 + i * 112
        s += TITULO.desenha(str(num), 56, y, 70, "#F2B134" if i == 0 else PAPEL)
        s += TEXTO.desenha(rot, 58, y + 33, 26, "#CFE3E0")
    x0, larg, base, alto = 452, 690, 318, 250
    somas = [sum(n for _, n in w) for w in semanas]
    topo, passo = max(max(somas), 1), larg / len(somas)
    s += r(x0, base, larg, 3, "#CFE3E0", 1, 'opacity=".45"')
    ultimo_x = -99
    for i, (w, n) in enumerate(zip(semanas, somas)):
        x = x0 + i * passo
        if n:
            h = max(6, n / topo * alto)
            s += r(round(x + 1.5, 1), round(base - h, 1), round(passo - 3, 1), round(h, 1), "#F2B134", 3)
        d = dt.date.fromisoformat(w[0][0])
        if d.day <= 7 and d.month % 2 == 0 and x - ultimo_x > 60 and x < x0 + larg - 40:
            s += TEXTO.desenha(MESES[d.month - 1], x, base + 38, 26, "#CFE3E0")
            ultimo_x = x
    return svg(1200, 400, s, f"{total} contribuições em 12 meses, {recentes} nos últimos 30 dias")


def main():
    ASSETS.mkdir(exist_ok=True)
    projetos = json.loads((RAIZ / "projetos.json").read_text(encoding="utf-8"))
    arquivos = {"cabecalho.svg": cabecalho(projetos)}
    arquivos |= {f'carta-{p["arquivo"]}.svg': carta(p) for p in projetos}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        try:
            arquivos["atividade.svg"] = atividade(*busca_dias(token))
        except OSError as erro:
            print(f"Painel mantido como estava, o GitHub não respondeu: {erro}")
    else:
        print("Sem GITHUB_TOKEN: o painel de atividade ficou como estava.")
    for nome, conteudo in arquivos.items():
        (ASSETS / nome).write_text(conteudo, encoding="utf-8", newline="\n")
        print("ok", nome, f"{len(conteudo) // 1024} KB")


if __name__ == "__main__":
    main()
