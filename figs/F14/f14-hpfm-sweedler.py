"""F14, Chapter 4, fig:hpfm-sweedler. The multiplication table of Sweedler's algebra, and its antipode as a rotation.

The program computes the table and the antipode from the rules on the basis x^i g^j.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

from _hopf14 import sweedler

H = sweedler()
VEC = {"1": {(0, 0): 1}, "g": {(0, 1): 1}, "x": {(1, 0): 1}, "gx": {(1, 1): -1}}       # gx = -xg
NAMES = list(VEC)


def name(v):
    """The name of a vector that is 0 or a basis vector up to sign."""
    if not v:
        return "0"
    for n, u in VEC.items():
        for s, sign in ((1, ""), (-1, "-")):
            if v == {b: s * k for b, k in u.items()}:
                return sign + n
    raise ValueError(v)


def times(m, n):
    (b, s), (c, t) = *VEC[m].items(), *VEC[n].items()
    return name({d: s * t * k for d, k in H.mul(b, c).items()})


def antipode(n):
    (b, s), = VEC[n].items()
    return name({d: s * k for d, k in H.anti(b).items()})


def minus(n):
    return n[1:] if n.startswith("-") else "-" + n


TABLE = [[times(m, n) for n in NAMES] for m in NAMES]
assert TABLE == [["1", "g", "x", "gx"], ["g", "1", "gx", "x"], ["x", "-gx", "0", "0"], ["gx", "-x", "0", "0"]]
assert antipode("x") == "gx" and antipode("gx") == "-x" and antipode("g") == "g"

ALT = ("Left: a table with the rows and columns 1, g, x, gx. The rows are 1, g, x, gx; then g, 1, gx, x; then x, -gx, 0, "
       "0; then gx, -x, 0, 0. The four cells with a minus sign or its mirror image without one are coloured. Right: a "
       "plane with the arrows x to the right, gx up, -x to the left and -gx down, and four curved arrows S from each "
       "arrow to the next one, counterclockwise.")


@figure("f14-hpfm-sweedler", size=(FULL, 2.2), alt=ALT)
def picture(a):
    w, h = 1.0, 0.8
    for i, m in enumerate(NAMES):
        a.label(((i + 0.5) * w, 4 * h + 0.32), m, pos="center", size="small")
        a.label((-0.4, (3.5 - i) * h), m, pos="center", size="small")
        for j in range(4):
            x, y = j * w, (3 - i) * h
            box = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
            if TABLE[i][j] != TABLE[j][i]:
                a.region(box, color="accent", k=0.8)
            a.polygon(box, color="muted", width=0.4)
            a.label((x + w / 2, y + h / 2), TABLE[i][j], pos="center", size="small",
                    color="muted" if TABLE[i][j] == "0" else "ink")
    ox, oy, r, s = 7.6, 2 * h, 1.35, 0.85
    a.segment((ox - 1.75, oy), (ox + 1.75, oy), color="light")
    a.segment((ox, oy - 1.75), (ox, oy + 1.75), color="light")
    v = "x"
    for k, pos in enumerate(("right", "above", "left", "below")):
        t = k * pi / 2
        a.arrow((ox, oy), (ox + r * cos(t), oy + r * sin(t)), width=1.2)
        a.label((ox + r * cos(t), oy + r * sin(t)), v, pos=pos, size="small", gap=4.0)
        arc = [(ox + s * cos(t + u), oy + s * sin(t + u)) for u in [0.16 + (pi / 2 - 0.32) * i / 24 for i in range(25)]]
        a.path(arc, color="accent", width=1.2, arrow="->")
        a.label((ox + 1.12 * cos(t + pi / 4), oy + 1.12 * sin(t + pi / 4)), "S", pos="center", size="small",
                color="accent")
        v = minus(antipode(v[1:])) if v.startswith("-") else antipode(v)
    assert v == "x"
