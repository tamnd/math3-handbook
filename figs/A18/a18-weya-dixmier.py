"""A18, Chapter 1, fig:weya-dixmier. The Dixmier conjectures DC_n (top row) and the Jacobian conjectures JC_n (bottom
row) for n = 1, 2, 3, 4. A vertical arrow DC_n => JC_n is thm:weya-dixmier-jacobian; a slanted arrow JC_2n => DC_n
(JC_2 => DC_1 and JC_4 => DC_2, the ones inside n <= 4) is the theorem of Tsuchimoto. Each box says what is known:
JC_1 true (a thick frame), the statements for n >= 3 false (grey, dashed frame), JC_2, DC_1, DC_2 open on 2026-12-29 (accent
frame; DC_1 also says that a preprint claims a proof). Checked: the map F of prop:weya-alpoege-map has det J_F = -2 as a polynomial identity over Q, and
sends (0, 0, -1/4), (1, -3/2, 13/2), (-1, 3/2, 13/2) to (-1/4, 0, 0); F^(4) = (F_1, F_2, F_3, x_4) has det -2 and the
same three points (with 0 added) have one image; and from "JC_1 true" and "JC_3, JC_4 false" the arrows give "DC_3, DC_4
false" and decide nothing else, so exactly JC_2, DC_1 and DC_2 stay open."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from fractions import Fraction as Fr  # noqa: E402


# ------------------------------------------------------------------ polynomials in x, y, z over Q
def padd(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def pmul(*ps):
    out = {(0, 0, 0): Fr(1)}
    for p in ps:
        new = {}
        for k1, v1 in out.items():
            for k2, v2 in p.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                new[k] = new.get(k, 0) + v1 * v2
        out = {k: v for k, v in new.items() if v}
    return out


def const(c):
    return {(0, 0, 0): Fr(c)} if c else {}


def scale(c, p):
    return {k: Fr(c) * v for k, v in p.items() if c}


def deriv(p, i):
    out = {}
    for k, v in p.items():
        if k[i]:
            kk = list(k)
            kk[i] -= 1
            out[tuple(kk)] = out.get(tuple(kk), 0) + k[i] * v
    return out


def ev(p, pt):
    s = Fr(0)
    for k, v in p.items():
        t = v
        for e, c in zip(k, pt):
            t *= Fr(c) ** e
        s += t
    return s


x, y, z = {(1, 0, 0): Fr(1)}, {(0, 1, 0): Fr(1)}, {(0, 0, 1): Fr(1)}
u = padd(const(1), pmul(x, y))                     # 1 + xy
w = padd(const(4), scale(3, pmul(x, y)))           # 4 + 3xy
F1 = padd(pmul(u, u, u, z), pmul(y, y, u, w))
F2 = padd(y, scale(3, pmul(x, u, u, z)), scale(3, pmul(x, y, y, w)))
F3 = padd(scale(2, x), scale(-3, pmul(x, x, y)), scale(-1, pmul(x, x, x, z)))
F = [F1, F2, F3]
J = [[deriv(f, j) for j in range(3)] for f in F]


def det3(M):
    t = []
    for (i, j, k), s in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((1, 0, 2), -1),
                         ((2, 1, 0), -1)):
        t.append(scale(s, pmul(M[0][i], M[1][j], M[2][k])))
    return padd(*t)


assert det3(J) == const(-2)
POINTS = [(0, 0, Fr(-1, 4)), (1, Fr(-3, 2), Fr(13, 2)), (-1, Fr(3, 2), Fr(13, 2))]
for p in POINTS:
    assert [ev(f, p) for f in F] == [Fr(-1, 4), 0, 0]
assert len(set(POINTS)) == 3
# F^(4) = (F1, F2, F3, x4): its Jacobian matrix is block diagonal with J_F and (1), so det = det J_F * 1 = -2,
# and the points (p, 0) have the image (-1/4, 0, 0, 0)
assert all([ev(f, p) for f in F] + [0] == [Fr(-1, 4), 0, 0, 0] for p in POINTS)

# ------------------------------------------------------------------ the logic of the diagram
NS = (1, 2, 3, 4)
ARROWS = [(f"DC{n}", f"JC{n}") for n in NS] + [(f"JC{2 * n}", f"DC{n}") for n in NS if 2 * n in NS]
assert ARROWS[4:] == [("JC2", "DC1"), ("JC4", "DC2")]
status = {"JC1": True, "JC3": False, "JC4": False}
changed = True
while changed:
    changed = False
    for a, b in ARROWS:
        if status.get(a) is True and b not in status:
            status[b], changed = True, True
        if status.get(b) is False and a not in status:
            status[a], changed = False, True
NODES = [f"{s}{n}" for s in ("DC", "JC") for n in NS]
OPEN = sorted(v for v in NODES if v not in status)
assert OPEN == ["DC1", "DC2", "JC2"]
assert {v for v in NODES if status.get(v) is False} == {"DC3", "DC4", "JC3", "JC4"}
assert [v for v in NODES if status.get(v) is True] == ["JC1"]

ALT = ("Two rows of four boxes. The top row holds DC 1 to DC 4, the bottom row JC 1 to JC 4. From each DC n an arrow "
       "goes straight down to JC n. Two slanted arrows go up and to the left, from JC 2 to DC 1 and from JC 4 to DC 2. "
       "The box JC 1 has a thick frame and the word true. The boxes JC 3, JC 4, DC 3 and DC 4 are grey with dashed "
       "frames and the word false. The boxes JC 2, DC 1 and DC 2 have frames in colour and the word open, on "
       "2026-12-29. The box DC 1 also says that a preprint claims a proof.")

DX, DY = 1.7, 1.6          # the spacing of the columns and the height of the top row
W, H = 0.42, 0.24          # half the width and half the height of a box


def center(v):
    n = int(v[2:])
    return (n * DX, DY if v.startswith("DC") else 0.0)


def edge_point(p, q):
    """The point where the segment from the center p toward q leaves the box at p."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = min(W / abs(dx) if dx else 1e9, H / abs(dy) if dy else 1e9)
    return (p[0] + t * dx, p[1] + t * dy)


@figure("a18-weya-dixmier", size=(4.25, 2.0), aspect="equal", alt=ALT)
def draw(c):
    for a, b in ARROWS:
        p, q = center(a), center(b)
        s, e = edge_point(p, q), edge_point(q, p)
        g = 0.06
        d = ((e[0] - s[0]) ** 2 + (e[1] - s[1]) ** 2) ** 0.5
        s = (s[0] + g * (e[0] - s[0]) / d, s[1] + g * (e[1] - s[1]) / d)
        e = (e[0] - g * (e[0] - s[0]) / d, e[1] - g * (e[1] - s[1]) / d)
        c.arrow(s, e, color="ink", width=style.VECTOR)
    for v in NODES:
        (px, py), st = center(v), status.get(v)
        n = v[2:]
        name = rf"\mathrm{{{v[:2]}}}_{n}"
        if st is True:
            c.rounded_rect(px - W, py - H, px + W, py + H, 0.08, color="ink", width=style.CURVE + 0.4)
            c.label((px, py), name, pos="center")
            word = "true"
        elif st is False:
            c.rounded_rect(px - W, py - H, px + W, py + H, 0.08, color="muted", width=style.VECTOR, dash="dashed",
                           fill="light!35")
            c.label((px, py), name, pos="center", color="muted")
            word = "false"
        else:
            c.rounded_rect(px - W, py - H, px + W, py + H, 0.08, color="accent", width=style.CURVE)
            c.label((px, py), name, pos="center")
            word = "open"
        top = v.startswith("DC")
        if v == "DC1":
            # a preprint of Zheglov claims a proof of DC_1; it was not refereed on 2026-12-29
            c.text((px, py + H), "claims a proof)", pos="above", size="footnotesize", gap=2.5)
            c.text((px, py + H), "open (a preprint", pos="above", size="footnotesize", gap=12.5)
            continue
        c.text((px, py + H if top else py - H), word, pos="above" if top else "below", size="footnotesize",
               color="muted" if st is False else "ink", gap=2.5)
