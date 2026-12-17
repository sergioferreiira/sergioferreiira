"""Desenhos animados das cartas, numa área de 284 x 176. Uma função arte_* vira um nome em perfil.json."""
from desenho import PAPEL, SUAVE, TINTA, r

OPACO = 'opacity=".25"'
CSS = """@keyframes pula{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-13px)}}
@keyframes entra{0%{transform:translateY(-22px)}55%,100%{transform:translateY(78px)}}
@keyframes luz{50%{opacity:.25}}
@keyframes laser{0%,100%{transform:translateY(0)}50%{transform:translateY(34px)}}
@keyframes cresce{0%{transform:scaleY(.12)}40%,100%{transform:scaleY(1)}}
@keyframes traca{0%{stroke-dashoffset:170}45%,100%{stroke-dashoffset:0}}
@keyframes liga{0%,45%{transform:translateX(0)}55%,95%{transform:translateX(var(--d))}100%{transform:translateX(0)}}
@keyframes cor{0%,45%{opacity:1}55%,95%{opacity:0}100%{opacity:1}}
.pula{animation:pula 2.4s ease-in-out infinite}.entra{animation:entra 2.6s cubic-bezier(.5,0,.3,1) infinite}
.luz{animation:luz 1.3s infinite}.laser{animation:laser 2.2s ease-in-out infinite}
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


def arte_scanner(c):
    carta = r(108, 20, 68, 94, PAPEL, 6, f'stroke="{TINTA}" stroke-width="3"') + r(118, 30, 48, 40, c, 2) + r(118, 78, 48, 5, TINTA, 2)
    s = r(98, 14, 68, 90, PAPEL, 6, f'stroke="{TINTA}" stroke-width="3" opacity=".75"')
    s += f'<g class="entra">{carta}</g><path d="M50 104h184l14 54a8 8 0 0 1-8 10H44a8 8 0 0 1-8-10z" fill="{TINTA}"/>'
    return s + r(72, 114, 140, 7, PAPEL, 3, 'class="luz"') + f'<circle class="luz" cx="222" cy="148" r="6" fill="{c}"/>'


def arte_nota(c):
    s = f'<path d="M82 16h120v140l-12-9-12 9-12-9-12 9-12-9-12 9-12-9-12 9-12-9-12 9z" fill="{PAPEL}" stroke="{TINTA}" stroke-width="4" stroke-linejoin="round"/>'
    x = 98
    for w in (4, 2, 6, 2, 3, 7, 2, 4, 2, 6, 3, 2, 5, 2):
        s += r(x, 32, w, 34, TINTA)
        x += w + 3
    for i, w in enumerate((46, 58, 38)):
        s += r(98, 82 + i * 18, w, 6, TINTA, 3) + r(168, 82 + i * 18, 18, 6, c, 3, f'class="luz" style="animation-delay:{i*.4}s"')
    return s + f'<g class="laser">{r(72, 27, 140, 10, "#FF3B30", 5, OPACO)}{r(72, 30.5, 140, 3, "#FF3B30", 1)}</g>'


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
