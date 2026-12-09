# Motor das cenas de papel dobrado: facetas com luz, fitas, leques, gumes acesos e sangria além do quadro 1672 × 941.
# Feito pela RNCWEB.
from math import hypot

LARGURA, ALTURA, SANGRIA = 1672, 941, 640

PAPEL = [(0, (10, 9, 8)), (.2, (31, 28, 25)), (.4, (76, 69, 62)), (.58, (138, 127, 115)),
         (.72, (189, 178, 163)), (.85, (226, 217, 203)), (.94, (243, 237, 227)), (1, (255, 251, 244))]
OURO = [(0, (14, 9, 5)), (.2, (46, 27, 12)), (.4, (118, 68, 27)), (.58, (194, 121, 50)),
        (.72, (236, 166, 88)), (.85, (252, 207, 146)), (.94, (255, 232, 197)), (1, (255, 248, 233))]


def _rampa(r, t):
    t = max(0, min(1, t))
    for (t0, c0), (t1, c1) in zip(r, r[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0)
            return [c0[i] + (c1[i] - c0[i]) * k for i in range(3)]
    return list(r[-1][1])


def cor(t, calor=0):
    t = max(0, min(1, t)) ** 1.25  # sombra mais funda sem apagar o realce
    a, b = _rampa(PAPEL, t), _rampa(OURO, t)
    return '#%02x%02x%02x' % tuple(round(a[i] + (b[i] - a[i]) * calor) for i in range(3))


def n(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def caminho(pts, fechar=True):
    return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + ('Z' if fechar else '')


def na_borda(p):
    x, y = p
    return x <= 1 or x >= LARGURA - 1 or y <= 1 or y >= ALTURA - 1


def _estender(de, ate):
    dx, dy = ate[0] - de[0], ate[1] - de[1]
    d = hypot(dx, dy) or 1
    return (ate[0] + dx / d * SANGRIA, ate[1] + dy / d * SANGRIA)


def sangrar(pts):
    # vértice encostado no quadro escorrega pra fora seguindo as arestas internas, então o desenho dentro do quadro não muda
    saida, m = [], len(pts)
    cx, cy = sum(p[0] for p in pts) / m, sum(p[1] for p in pts) / m
    for i, v in enumerate(pts):
        if not na_borda(v):
            saida.append(v)
            continue
        p, q = pts[i - 1], pts[(i + 1) % m]
        novos = [_estender(p, v)] if not na_borda(p) else []
        novos += [_estender(q, v)] if not na_borda(q) else []
        saida += novos or [_estender((cx, cy), v)]
    return saida


def suave(pts, passos=8):
    # Catmull-Rom: a curva passa por todos os pontos dados
    if len(pts) < 3:
        return list(pts)
    pts = list(pts)
    if na_borda(pts[0]):
        pts.insert(0, _estender(pts[1], pts[0]))
    if na_borda(pts[-1]):
        pts.append(_estender(pts[-2], pts[-1]))
    ext = [pts[0]] + pts + [pts[-1]]
    saida = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for k in range(passos):
            t = k / passos
            t2, t3 = t * t, t * t * t
            saida.append(tuple(.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                     + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in range(2)))
    saida.append(ext[-2])
    return saida


def reamostrar(pts, quantos):
    acum = [0]
    for a, b in zip(pts, pts[1:]):
        acum.append(acum[-1] + hypot(b[0] - a[0], b[1] - a[1]))
    total, saida, j = acum[-1] or 1, [], 0
    for i in range(quantos + 1):
        alvo = total * i / quantos
        while j < len(acum) - 2 and acum[j + 1] < alvo:
            j += 1
        seg = (acum[j + 1] - acum[j]) or 1
        k = (alvo - acum[j]) / seg
        saida.append((pts[j][0] + (pts[j + 1][0] - pts[j][0]) * k, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * k))
    return saida


class Cena:
    def __init__(self, nome):
        self.nome, self.conta = nome, 0
        self.defs = {c: [] for c in ('fundo', 'meio', 'frente')}
        self.itens = {c: [] for c in ('fundo', 'meio', 'frente')}
        self.gumes = {c: [] for c in ('fundo', 'meio', 'frente')}

    def _gradiente(self, camada, a, b, meio=None):
        self.conta += 1
        gid = f'{self.nome}-{self.conta}'
        paradas = [(0, cor(a[2], a[3]))] + ([(meio[0], cor(meio[1], meio[2]))] if meio else []) + [(1, cor(b[2], b[3]))]
        self.defs[camada].append(
            f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{n(a[0])}" y1="{n(a[1])}" x2="{n(b[0])}" y2="{n(b[1])}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in paradas) + '</linearGradient>')
        return gid

    def bruto(self, camada, svg):
        self.itens[camada].append(svg)

    def face(self, pts, a, b, camada='meio', meio=None, cls='face'):
        # a e b: (x, y, tom, calor) — a luz corre de a até b
        gid = self._gradiente(camada, a, b, meio)
        self.itens[camada].append(f'<path class="{cls}" fill="url(#{gid})" d="{caminho(sangrar(pts))}"/>')

    def fita(self, borda_a, borda_b, tom, camada='meio', partes=40, cls='fita', vincos=False):
        # tom(i, t) -> (tom, calor) chapado, ou ((tom_a, calor_a), (tom_b, calor_b)) com luz correndo de uma borda à outra
        A = reamostrar(suave(borda_a), partes)
        B = reamostrar(suave(borda_b), partes)
        grupos = []
        for i in range(partes):
            r = tom(i, (i + .5) / partes)
            if isinstance(r[0], tuple):
                grupos.append((r, [i]))
                continue
            chave = cor(round(r[0] * 40) / 40, round(r[1] * 20) / 20)
            if grupos and grupos[-1][0] == chave:
                grupos[-1][1].append(i)
            else:
                grupos.append((chave, [i]))
        for chave, idx in grupos:
            pts = [A[idx[0]]] + [A[j + 1] for j in idx] + [B[j + 1] for j in reversed(idx)] + [B[idx[0]]]
            if isinstance(chave, tuple):
                i = idx[0]
                ma = ((A[i][0] + A[i + 1][0]) / 2, (A[i][1] + A[i + 1][1]) / 2)
                mb = ((B[i][0] + B[i + 1][0]) / 2, (B[i][1] + B[i + 1][1]) / 2)
                if hypot(mb[0] - ma[0], mb[1] - ma[1]) < .5:
                    mb = (ma[0] + .5, ma[1] + .5)
                gid = self._gradiente(camada, (*ma, *chave[0]), (*mb, *chave[1]))
                chave = f'url(#{gid})'
            self.itens[camada].append(f'<path class="{cls}" fill="{chave}" stroke="{chave}" d="{caminho(pts)}"/>')
        if vincos:
            self.itens[camada].append('<path class="vinco" d="' + ''.join(caminho([A[i], B[i]], False) for i in range(1, partes)) + '"/>')

    def leque(self, pivo, arco, tom, camada='meio', partes=12, cls='prega'):
        # pregas saindo de um pivô; tom(i, t) -> ((tom_pivo, calor_pivo), (tom_arco, calor_arco))
        Q = reamostrar(suave(arco), partes)
        for i in range(partes):
            (tp, cp), (ta, ca) = tom(i, (i + .5) / partes)
            m = ((Q[i][0] + Q[i + 1][0]) / 2, (Q[i][1] + Q[i + 1][1]) / 2)
            gid = self._gradiente(camada, (*pivo, tp, cp), (*m, ta, ca))
            self.itens[camada].append(f'<path class="{cls}" fill="url(#{gid})" stroke="url(#{gid})" d="{caminho([pivo, Q[i], Q[i + 1]])}"/>')

    def gume(self, pts, forca=1, camada='frente', curvo=True):
        d = caminho(suave(pts) if curvo else sangrar_linha(pts), False)
        self.gumes[camada].append(f'<path d="{d}" pathLength="1" style="--forca:{forca}"/>')

    def luz(self, x, y, rx, ry=None, forca=1, camada='frente', halo=True):
        ry = ry or rx
        if halo:
            self.itens[camada].append(f'<ellipse class="luz luz--halo" cx="{n(x)}" cy="{n(y)}" rx="{n(rx * 3.2)}" ry="{n(ry * 3.2)}" style="--forca:{forca}"/>')
        self.itens[camada].append(f'<ellipse class="luz" cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry)}" style="--forca:{forca}"/>')

    def camada(self, nome):
        defs = f'<defs>{"".join(self.defs[nome])}</defs>' if self.defs[nome] else ''
        gumes = f'<g class="gumes">{"".join(self.gumes[nome])}</g>' if self.gumes[nome] else ''
        return (f'<svg class="camada camada--{nome}" viewBox="0 0 {LARGURA} {ALTURA}" aria-hidden="true" focusable="false">'
                f'{defs}{"".join(self.itens[nome])}{gumes}</svg>')

    def svg(self):
        return ''.join(self.camada(c) for c in ('fundo', 'meio', 'frente'))


def sangrar_linha(pts):
    pts = list(pts)
    if na_borda(pts[0]):
        pts[0] = _estender(pts[1], pts[0])
    if na_borda(pts[-1]):
        pts[-1] = _estender(pts[-2], pts[-1])
    return pts
