"""As peças do README: cabeçalho, carta de projeto, fluxo, teclado e painel 3D."""
import datetime as dt

from artes import ARTES, CSS as CSS_ARTES
from desenho import CLARO, FEIXE, FORTE, MESA, PAPEL, PERFIL, SUAVE, TEXTO, TINTA, TITULO, moldura, n, poli, r, svg, tom

PROJETOS = {p["id"]: p for p in PERFIL["projetos"]}


def cabecalho():
    w, h, t = 1200, 420, 9
    css = CSS_ARTES + f"""@keyframes feixe{{from{{transform:translateX(-140px)}}to{{transform:translateX({w+60}px)}}}}
@keyframes some{{0%{{fill-opacity:0}}9%{{fill-opacity:0}}13%{{fill-opacity:1}}}}
@keyframes sai{{from{{transform:translate(0,430px) rotate(0deg)}}}}
@keyframes salta{{0%,9%,100%{{transform:translateY(0)}}4%{{transform:translateY(-26px)}}}}
@keyframes desce{{from{{transform:translateY(0)}}to{{transform:translateY(42px)}}}}
.fx{{animation:feixe {t}s linear infinite}}.l{{animation:some {t}s linear infinite}}.s{{animation:salta {t}s ease-out infinite}}.d{{animation:desce 2.6s linear infinite}}"""
    quando = lambda x: f"{(x + 60) / (w + 200) * t:.2f}s"
    # chão em perspectiva
    fundo = "".join(f'<path d="M{600+i*26} 250L{600+i*150} 430"/>' for i in range(-12, 13))
    linhas = "".join(f'<path d="M0 {250+(k*k)*7}H{w}"/>' for k in range(6))
    s = f'<g fill="none" stroke="{FEIXE}" stroke-width="1.5" opacity=".13">{fundo}{linhas}</g>'
    # nome: o contorno fica, o preenchimento some e volta quando o feixe passa
    for i, palavra in enumerate(PERFIL["nome"]):
        for x, d in TITULO.letras(palavra, 64, 152 + i * 106, 114):
            s += f'<path class="l" style="animation-delay:{quando(x)}" d="{d}" fill="{PAPEL}" stroke="{PAPEL}" stroke-width="2"/>'
    # frases digitadas, uma de cada vez
    frases, vez = PERFIL["frases"], 4.5
    ciclo = vez * len(frases)
    fim = (vez - 0.6) / ciclo * 100
    css += f"@keyframes fr{{0%,{fim:.2f}%{{opacity:1}}{fim+.01:.2f}%,100%{{opacity:0}}}}@keyframes pisca{{50%{{opacity:0}}}}.cur{{animation:pisca 1s steps(1) infinite}}"
    for i, frase in enumerate(frases):
        css += f".f{i}{{opacity:{int(i == 0)};animation:fr {ciclo}s linear infinite}}"
        for k, (_, d) in enumerate(TEXTO.letras(frase, 68, 338, 35)):
            s += f'<path class="f{i}" style="animation-delay:{i*vez+k*.035:.2f}s" d="{d}" fill="{CLARO}"/>'
    s += r(68, 358, 26, 5, FEIXE, 2, 'class="cur"')
    # leque de cartas
    ps = PERFIL["projetos"]
    for i, p in enumerate(ps):
        ang = (i - (len(ps) - 1) / 2) * 12.5
        css += f".c{i}{{transform:rotate({ang:.1f}deg);animation:sai .9s cubic-bezier(.2,.8,.2,1) {i*.12:.2f}s backwards}}"
        s += (
            f'<g class="s" style="animation-delay:{quando(780 + i*70)}"><g transform="translate(920 570)"><g class="c{i}"><g transform="translate(-82 -462)">'
            + r(0, 0, 164, 230, TINTA, 13) + r(6, 6, 152, 218, p["cor"], 9)
            + f'<g transform="translate(5 50) scale(.54)">{ARTES[p["arte"]](p["cor"])}</g>'
            + r(18, 176, 92, 9, TINTA, 4) + r(18, 194, 60, 9, TINTA, 4, 'opacity=".5"') + "</g></g></g></g>"
        )
    s += f'<g class="fx"><g transform="translate(-120 0)">{r(0, 0, 120, h, "url(#fx)")}{r(119, 0, 3, h, FEIXE)}</g></g>'
    return svg(w, h, moldura(w, h, s), f'{" ".join(PERFIL["nome"])}. {frases[0]}.', css)


def carta(p, i):
    c, pronto = p["cor"], "constru" not in p["status"]
    css = CSS_ARTES + f"""@keyframes foil{{0%{{transform:translateX(-420px)}}38%,100%{{transform:translateX(520px)}}}}
@keyframes volta{{to{{stroke-dashoffset:-1372}}}}@keyframes onda{{to{{r:13px;opacity:0}}}}
.foil{{animation:foil 7s ease-in-out {i*.5}s infinite}}.volta{{stroke-dasharray:150 1222;animation:volta 6s linear {-i*1.1:.1f}s infinite}}.onda{{animation:onda 1.8s ease-out infinite}}"""
    s = (
        '<defs><clipPath id="k"><rect x="8" y="8" width="284" height="404" rx="13"/></clipPath><linearGradient id="f">'
        '<stop stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="#7CF5D0" stop-opacity=".5"/><stop offset=".5" stop-color="#fff" stop-opacity=".75"/>'
        '<stop offset=".7" stop-color="#B9A3EC" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
    )
    s += r(0, 0, 300, 420, TINTA, 20) + f'<g clip-path="url(#k)">{r(8, 8, 284, 404, PAPEL)}{r(8, 8, 284, 176, c)}'
    s += f'<g transform="translate(8 8)">{ARTES[p["arte"]](c)}</g>'
    s += f'<g class="foil"><path d="M60 0h130L90 190H-40z" fill="url(#f)"/></g>{r(8, 184, 284, 240, PAPEL)}{r(8, 184, 284, 4, TINTA)}</g>'
    s += r(4, 4, 292, 412, "none", 17, f'class="volta" stroke="{c}" stroke-width="4" stroke-linecap="round"')
    s += TITULO.desenha(p["nome"], 24, 224, 29, TINTA) + FORTE.desenha(p["tipo"], 24, 247, 15.5, SUAVE)
    for k, linha in enumerate(TEXTO.quebra(p["texto"], 17.5, 252)):
        s += TEXTO.desenha(linha, 24, 280 + k * 23, 17.5, TINTA)
    ponto = "#1E9E77" if pronto else "#C98A12"
    s += r(24, 367, 252, 2, TINTA, 0, 'opacity=".16"')
    s += f'<circle class="onda" cx="30" cy="388" r="5" fill="{ponto}"/><circle cx="30" cy="388" r="5" fill="{ponto}"/>'
    s += FORTE.desenha(p["status"], 43, 393, 14.5, TINTA) + TEXTO.desenha(p["tecnologia"], 276, 393, 14.5, SUAVE, "fim")
    return svg(300, 420, s, f'{p["nome"]}: {p["texto"]}', css)


def fluxo():
    f, w, h, bw, bh = PERFIL["fluxo"], 900, 620, 204, 128
    pos = lambda b: (145 + b["coluna"] * 305, 108 + b["linha"] * 202)
    css = CSS_ARTES + "@keyframes corre{to{stroke-dashoffset:-28}}@keyframes anda{0%{offset-distance:0%;opacity:0}12%,88%{opacity:1}100%{offset-distance:100%;opacity:0}}.corre{stroke-dasharray:8 6;animation:corre 1s linear infinite}"
    fios = cartas = rotulos = ""
    for k, (de, para, rot) in enumerate(f["ligacoes"]):
        (x1, y1), (x2, y2) = pos(f["blocos"][de]), pos(f["blocos"][para])
        deitado = y1 == y2
        if deitado:
            x1, x2 = x1 + bw / 2, x2 - bw / 2
        else:
            y1, y2 = y1 + bh / 2, y2 - bh / 2
        caminho = f"M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"
        fios += f'<path class="corre" d="{caminho}" fill="none" stroke="{FEIXE}" stroke-width="3"/>'
        cor = f["blocos"][de].get("projeto")
        cor = PROJETOS[cor]["cor"] if cor else PAPEL
        for j in range(2):
            volta = rot == "vai e volta" and j
            css += f'.a{k}{j}{{offset-path:path("{caminho}");offset-rotate:0deg;animation:anda 3s linear {-(k*.4+j*1.5):.1f}s infinite{" reverse" if volta else ""}}}'
            cartas += f'<g class="a{k}{j}">{r(-11, -15, 22, 30, TINTA, 4)}{r(-8, -12, 16, 24, cor, 2)}</g>'
        if deitado:
            palavras = TEXTO.quebra(rot, 19, 88)
            for q, linha in enumerate(palavras):
                rotulos += TEXTO.desenha(linha, (x1 + x2) / 2, y1 - 24 - (len(palavras) - 1 - q) * 21, 19, CLARO, "meio")
        else:
            rotulos += TEXTO.desenha(rot, x1 + 24, (y1 + y2) / 2 + 7, 19, CLARO)
    blocos = ""
    for b in f["blocos"].values():
        x, y = pos(b)
        p = PROJETOS.get(b.get("projeto"))
        blocos += r(x - bw / 2, y - bh / 2, bw, bh, TINTA, 14, f'stroke="{p["cor"] if p else CLARO}" stroke-width="3"')
        if p:
            blocos += f'<clipPath id="b{n(x)}{n(y)}"><rect x="{n(x-57)}" y="{n(y-56)}" width="114" height="70" rx="8"/></clipPath><g clip-path="url(#b{n(x)}{n(y)})">{r(x-57, y-56, 114, 70, p["cor"])}<g transform="translate({n(x-57)} {n(y-56)}) scale(.401)">{ARTES[p["arte"]](p["cor"])}</g></g>'
        else:
            for q in range(4):
                blocos += poli([(x, y - 28 - q * 8), (x + 44, y - 12 - q * 8), (x, y + 4 - q * 8), (x - 44, y - 12 - q * 8)], (CLARO, PAPEL)[q % 2], f'stroke="{TINTA}" stroke-width="2"')
        blocos += FORTE.desenha(b["nome"], x, y + 45, 22, PAPEL, "meio")
    titulo = "".join(TITULO.desenha(l, 40, 486 + q * 66, 66, PAPEL) for q, l in enumerate(f["titulo"]))
    return svg(w, h, moldura(w, h, fios + cartas + blocos + rotulos + titulo), "Fluxo: " + "; ".join(f'{f["blocos"][a]["nome"]} para {f["blocos"][b]["nome"]} ({t})' for a, b, t in f["ligacoes"]), css)


def teclado():
    w, css = 900, "@keyframes tecla{0%,7%,100%{transform:translateY(0)}3%{transform:translateY(8px)}}@keyframes brilho{0%,10%,100%{opacity:0}3%{opacity:.55}}.t{animation:tecla 7s ease-out infinite}.b{animation:brilho 7s ease-out infinite}"
    s, y, k = "", 66, 0
    for g in PERFIL["tecnologias"]:
        s += FORTE.desenha(g["titulo"], 46, y, 21, g["cor"])
        y += 20
        x = 46
        for nome in g["teclas"]:
            lt = FORTE.largura(nome, 24) + 46
            if x + lt > w - 40:
                x, y = 46, y + 80
            a = f'style="animation-delay:{k*.21:.2f}s"'
            s += r(x, y + 10, lt, 56, TINTA, 12) + f'<g class="t" {a}>' + r(x, y, lt, 56, tom(g["cor"], -.35), 12) + r(x + 4, y + 2, lt - 8, 46, PAPEL, 9)
            s += r(x + 4, y + 2, lt - 8, 46, g["cor"], 9, f'class="b" opacity="0" {a}') + FORTE.desenha(nome, x + lt / 2, y + 33, 24, TINTA, "meio") + "</g>"
            x, k = x + lt + 12, k + 1
        y += 116
    h = y - 16
    return svg(w, h, moldura(w, h, s), "; ".join(f'{g["titulo"]}: {", ".join(g["teclas"])}' for g in PERFIL["tecnologias"]), css)


MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()


def resumo(total, semanas):
    dias = [d for s in semanas for d in s]
    nums = [q for _, q in dias]
    corte = (dt.date.fromisoformat(dias[-1][0]) - dt.timedelta(days=29)).isoformat()
    seq, resto = 0, nums[:-1] if nums[-1] == 0 else nums  # o dia de hoje ainda pode receber commit
    for q in reversed(resto):
        if not q:
            break
        seq += 1
    return {"total": total, "sequencia": seq, "recorde": max(nums), "ultimos_30": sum(q for d, q in dias if d >= corte)}


def painel(total, semanas, agora):
    cfg, w, h = PERFIL["painel"], 900, 600
    t, info = cfg["segundos_do_feixe"], resumo(total, semanas)
    sem = semanas[-cfg["semanas"]:]
    q = len(sem)
    ux, uy, vx, vy = 700 / q, -152 / q, 14.5, 11.5  # passo de uma semana e de um dia na tela
    P = lambda a, b, z=0: (52 + a * ux + b * vx, 448 + a * uy + b * vy - z)
    maior = max([c for s in sem for _, c in s] + [1])
    alt = min(cfg["altura_da_carta"], 235 / maior)
    cor = lambda i: [c for minimo, c in cfg["faixas"] if i + 1 >= minimo][-1]
    css = f"""@keyframes cai{{from{{transform:translateY(-300px);opacity:0}}}}
@keyframes pulso{{0%,8%,100%{{transform:translateY(0)}}3%{{transform:translateY(-12px)}}}}
@keyframes varre{{0%{{transform:translate(0,0);opacity:0}}4%,92%{{opacity:1}}96%,100%{{transform:translate({n(q*ux)}px,{n(q*uy)}px);opacity:0}}}}
@keyframes pisca{{50%{{opacity:.2}}}}
.k{{animation:cai .55s cubic-bezier(.3,.9,.4,1) backwards}}.p{{animation:pulso {t}s ease-out infinite}}.v{{animation:varre {t}s linear infinite}}.o{{animation:pisca 1.6s infinite}}"""
    chao = corpo = meses = ""
    m = 0.1
    ultimo = None
    for a in range(q - 1, -1, -1):
        grupo = ""
        for b, (_, c) in enumerate(sem[a]):
            cantos = lambda z: [P(a + m, b + m, z), P(a + 1 - m, b + m, z), P(a + 1 - m, b + 1 - m, z), P(a + m, b + 1 - m, z)]
            chao += poli(cantos(0), FEIXE, 'opacity=".1"')
            for i in range(c):
                z, k = i * alt, cor(i)
                A, B, Cc, D = cantos(z + alt * .82)
                a0, _, c0, d0 = cantos(z)
                grupo += (
                    f'<g class="k" style="animation-delay:{a/q*1.8+i*.06:.2f}s">'
                    + poli([A, D, d0, a0], tom(k, -.45)) + poli([D, Cc, c0, d0], tom(k, -.25)) + poli([A, B, Cc, D], k) + "</g>"
                )
        if grupo:
            corpo += f'<g class="p" style="animation-delay:{(a/q*.96-.02)*t:.2f}s">{grupo}</g>'
    for a, s in enumerate(sem):
        mes = int(s[-1][0][5:7])
        if ultimo is not None and mes != ultimo and a < q - 1:
            x, y = P(a, 7)
            meses += f'<g transform="translate({n(x)} {n(y+24)}) rotate(-12)">{TEXTO.desenha(MESES[mes-1], 0, 0, 20, CLARO)}</g>'
        ultimo = mes
    f0, f7 = P(0, -.3), P(0, 7.3)
    feixe = (
        f'<g class="v">{poli([f0, f7, (f7[0], f7[1]-150), (f0[0], f0[1]-150)], "url(#cortina)")}'
        f'<path d="M{n(f0[0])} {n(f0[1])}L{n(f7[0])} {n(f7[1])}" stroke="{FEIXE}" stroke-width="4" stroke-linecap="round"/></g>'
    )
    s = f'<defs><linearGradient id="cortina" x1="0" y1="1" x2="0" y2="0"><stop stop-color="{FEIXE}" stop-opacity=".5"/><stop offset="1" stop-color="{FEIXE}" stop-opacity="0"/></linearGradient>'
    # odômetro: cada casa rola até o número certo
    s += f'<clipPath id="odo"><rect x="40" y="46" width="420" height="92"/></clipPath></defs><g clip-path="url(#odo)">'
    x = 46
    for i, alg in enumerate(str(total)):
        larg = TITULO.largura(alg, 104)
        css += f"@keyframes r{i}{{from{{transform:translateY({int(alg)*100+1000}px)}}}}.r{i}{{animation:r{i} {1.6+i*.5:.1f}s cubic-bezier(.15,.85,.25,1) backwards}}"
        rolo = "".join(TITULO.desenha(str(z % 10), x + larg / 2, 130 - (int(alg) + 10 - z) * 100, 104, cfg["faixas"][2][1], "meio") for z in range(int(alg) + 11))
        s += f'<g class="r{i}">{rolo}</g>'
        x += larg
    s += "</g>" + TEXTO.desenha("contribuições em 12 meses", 50, 172, 25, PAPEL)
    s += f'<circle class="o" cx="57" cy="199" r="6" fill="{FEIXE}"/>' + TEXTO.desenha(f"atualizado em {agora.day} {MESES[agora.month-1]}, {agora:%H:%M}", 72, 206, 20, CLARO)
    s += chao + corpo + meses + feixe
    for i, (num, rot) in enumerate(((info["ultimos_30"], "em 30 dias"), (info["recorde"], "recorde num dia"), (info["sequencia"], "dias seguidos"))):
        x = 396 + i * 168
        s += TITULO.desenha(str(num), x, 546, 46, PAPEL) + TEXTO.desenha(rot, x, 571, 19, CLARO)
    return svg(w, h, moldura(w, h, s), f'{total} contribuições em 12 meses, {info["ultimos_30"]} nos últimos 30 dias', css)
