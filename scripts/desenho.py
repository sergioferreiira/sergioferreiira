"""Base comum: cores, texto convertido em desenho e atalhos de SVG."""
import json
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

RAIZ = Path(__file__).resolve().parent.parent
PERFIL = json.loads((RAIZ / "perfil.json").read_text(encoding="utf-8"))
C = PERFIL["cores"]
TINTA, MESA, PAPEL, SUAVE, CLARO, FEIXE = (C[k] for k in ("tinta", "mesa", "papel", "suave", "claro", "feixe"))


def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Fonte:
    """Texto vira desenho, então aparece igual em qualquer aparelho."""

    def __init__(self, arquivo):
        f = TTFont(RAIZ / "scripts" / "fontes" / arquivo)
        self.mapa, self.glifos, self.upm = f.getBestCmap(), f.getGlyphSet(), f["head"].unitsPerEm

    def _g(self, c):
        return self.glifos[self.mapa.get(ord(c), ".notdef")]

    def largura(self, texto, tam):
        return sum(self._g(c).width for c in texto) * tam / self.upm

    def letras(self, texto, x, y, tam):
        """Devolve [(x, desenho)] com uma entrada por letra, para animar cada uma."""
        e, saida = tam / self.upm, []
        for c in texto:
            pena = SVGPathPen(self.glifos, ntos=n)
            self._g(c).draw(TransformPen(pena, (e, 0, 0, -e, x, y)))
            if pena.getCommands():
                saida.append((x, pena.getCommands()))
            x += self._g(c).width * e
        return saida

    def desenha(self, texto, x, y, tam, cor, ancora="inicio", extra=""):
        x -= {"inicio": 0, "meio": 0.5, "fim": 1}[ancora] * self.largura(texto, tam)
        d = "".join(p for _, p in self.letras(texto, x, y, tam))
        return f'<path fill="{cor}" d="{d}" {extra}/>'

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


TITULO, TEXTO, FORTE = Fonte("titulo.ttf"), Fonte("texto.ttf"), Fonte("texto-forte.ttf")


def r(x, y, w, h, cor, raio=0, extra=""):
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{raio}" fill="{cor}" {extra}/>'


def poli(pontos, cor, extra=""):
    return f'<path fill="{cor}" d="M{"L".join(f"{n(x)} {n(y)}" for x, y in pontos)}Z" {extra}/>'


def tom(cor, f):
    """f < 0 escurece, f > 0 clareia."""
    alvo = 255 if f > 0 else 0
    return "#" + "".join(f"{round(int(cor[i:i+2], 16) + (alvo - int(cor[i:i+2], 16)) * abs(f)):02x}" for i in (1, 3, 5))


def svg(w, h, corpo, titulo, css=""):
    titulo = titulo.replace("&", "&amp;").replace("<", "&lt;")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f"<title>{titulo}</title><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
        f"{corpo}</svg>\n"
    )


def moldura(w, h, conteudo):
    """Mesa de jogo com cantos de mira, usada em todos os painéis."""
    cantos = ""
    for x, sx in ((22, 1), (w - 22, -1)):
        for y, sy in ((22, 1), (h - 22, -1)):
            cantos += f"M{x} {y+14*sy}V{y}H{x+14*sx}"
    return (
        f'<defs><clipPath id="m"><rect width="{w}" height="{h}" rx="24"/></clipPath>'
        f'<linearGradient id="fx"><stop stop-color="{FEIXE}" stop-opacity="0"/><stop offset="1" stop-color="{FEIXE}" stop-opacity=".38"/></linearGradient></defs>'
        f'<g clip-path="url(#m)">{r(0, 0, w, h, TINTA)}{r(10, 10, w-20, h-20, MESA, 16)}{conteudo}</g>'
        f'<path d="{cantos}" fill="none" stroke="{FEIXE}" stroke-width="2.5" opacity=".55"/>'
    )
