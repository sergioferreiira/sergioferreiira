"""Desenhos animados dos cartões, numa área de 284 x 176. Uma função arte_* vira um nome em perfil.json."""
from desenho import CLARO, PAPEL, SUAVE, TINTA, r

CSS = """@keyframes pula{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-13px)}}
@keyframes luz{50%{opacity:.25}}
@keyframes cresce{0%{transform:scaleY(.12)}40%,100%{transform:scaleY(1)}}
@keyframes traca{0%{stroke-dashoffset:170}45%,100%{stroke-dashoffset:0}}
@keyframes liga{0%,45%{transform:translateX(0)}55%,95%{transform:translateX(var(--d))}100%{transform:translateX(0)}}
@keyframes cor{0%,45%{opacity:1}55%,95%{opacity:0}100%{opacity:1}}
.pula{animation:pula 2.4s ease-in-out infinite}
.luz{animation:luz 1.3s infinite}
.cresce{transform-box:fill-box;transform-origin:50% 100%;animation:cresce 5s cubic-bezier(.2,.9,.3,1) infinite}
.traca{stroke-dasharray:170;animation:traca 5s ease-out infinite}
.liga{animation:liga 5s ease-in-out infinite}.cor{animation:cor 5s ease-in-out infinite}"""


def arte_estande(c):
    s = r(52, 78, 8, 82, TINTA) + r(224, 78, 8, 82, TINTA)
    for i, a in enumerate((-8, 0, 8)):
        s += f'<g class="pula" style="animation-delay:{i*.35:.2f}s"><g transform="translate({112+i*30} 120) rotate({a})">{r(-12, -30, 24, 36, PAPEL, 3)}{r(-8, -26, 16, 14, c, 1)}</g></g>'
    s += r(40, 120, 204, 46, TINTA, 4)
    for i in range(6):
        s += f'<path d="M{46+i*32} 36h32v36a16 16 0 0 1-32 0z" fill="{PAPEL if i % 2 else TINTA}"/>'
    return s


def arte_codigo(c):
    s = r(34, 22, 216, 134, TINTA, 10) + r(34, 46, 216, 3, c)
    for i in range(3):
        s += f'<circle cx="{52+i*16}" cy="34" r="5" fill="{PAPEL if i else c}"/>'
    for i, (x, w, cor) in enumerate(((54, 62, c), (72, 104, PAPEL), (72, 78, CLARO), (90, 92, PAPEL), (54, 44, c))):
        s += r(x, 62 + i * 18, w, 8, cor, 4, f'class="luz" style="animation-delay:{i*.26:.2f}s"')
    return s


def arte_alvo(c):
    s = r(40, 152, 204, 6, TINTA, 3)
    for raio, cor in ((62, TINTA), (47, PAPEL), (32, TINTA), (17, c)):
        s += f'<circle cx="142" cy="86" r="{raio}" fill="{cor}"/>'
    return s + f'<g class="pula"><path d="M142 86L206 30" stroke="{PAPEL}" stroke-width="7" stroke-linecap="round"/><path d="M200 36l2-20 16-8 2 14 14 2-10 16z" fill="{PAPEL}" stroke="{TINTA}" stroke-width="3"/></g>'


def arte_lista(c):
    s = r(70, 14, 144, 148, TINTA, 10) + r(80, 24, 124, 128, PAPEL, 4)
    for i, w in enumerate((62, 48, 56)):
        y = 40 + i * 36
        s += r(92, y, 22, 22, c, 5) + r(126, y + 7, w, 8, TINTA, 4)
        s += f'<path class="luz" style="animation-delay:{i*.4:.1f}s" d="M97 {y+11}l5 6 9-11" fill="none" stroke="{TINTA}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    return s


def arte_sobe(c):
    s = r(52, 132, 180, 24, TINTA, 8) + r(66, 141, 60, 6, c, 3, 'class="luz"')
    return s + f'<g class="pula"><path d="M142 20l48 50h-28v46h-40V70H94z" fill="{PAPEL}" stroke="{TINTA}" stroke-width="5" stroke-linejoin="round"/></g>'


def arte_barras(c):
    s = r(40, 152, 204, 6, TINTA, 3)
    for i, h in enumerate((34, 52, 44, 78, 112)):
        s += r(50 + i * 38, 152 - h, 28, h, TINTA if i < 4 else PAPEL, 3, f'stroke="{TINTA}" stroke-width="4" class="cresce" style="animation-delay:{i*.14:.2f}s"')
    return s + f'<path class="traca" d="M50 92L98 70L134 80L176 42" fill="none" stroke="{PAPEL}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'


def arte_chaves(c):
    s = r(50, 22, 184, 134, TINTA, 10)
    for i, ligado in enumerate((1, 0, 1)):
        y, a = 44 + i * 34, f'style="animation-delay:{i*1.1:.1f}s;--d:{-18 if ligado else 18}px"'
        frente, fundo = (c, SUAVE) if ligado else (SUAVE, c)
        s += r(68, y + 4, (78, 60, 70)[i], 9, PAPEL, 4) + r(176, y - 2, 40, 22, fundo, 11) + r(176, y - 2, 40, 22, frente, 11, f'class="cor" {a}')
        s += f'<circle class="liga" {a} cx="{205 if ligado else 187}" cy="{y+9}" r="8" fill="{PAPEL}"/>'
    return s


ARTES = {k[5:]: v for k, v in list(globals().items()) if k.startswith("arte_")}
