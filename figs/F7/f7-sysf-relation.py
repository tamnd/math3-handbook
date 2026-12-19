"""F7, Chapter 5, fig:sysf-relation. The relational reading of the type X → X.

The relation R : Nat ↔ Bool relates the numeral of n to true when n is even and to false when n is odd. The pair
(succ, not) is in the relation of X → X with X sent to R: succ adds one, not swaps the Booleans, and the parity of
n + 1 is the negation of the parity of n. The figure checks this on the numerals 0, ..., 4 that it draws, and draws
the images of the two related pairs (1, false) and (2, true) as dashed lines.
"""

from mhb.figlib import FULL, figure

NUMS = [0, 1, 2, 3, 4]
BOOLS = ["true", "false"]


def rel(n, b):
    return b == ("true" if n % 2 == 0 else "false")


def succ(n):
    return n + 1


def neg(b):
    return "false" if b == "true" else "true"


R = [(n, b) for n in NUMS for b in BOOLS if rel(n, b)]
assert R == [(0, "true"), (1, "false"), (2, "true"), (3, "false"), (4, "true")]
# (succ, not) is in [[X → X]]: related arguments give related results
assert all(rel(succ(n), neg(b)) for n, b in R if succ(n) in NUMS)
PAIRS = [(1, "false"), (2, "true")]
IMAGES = [(succ(n), neg(b)) for n, b in PAIRS]
assert all(p in R for p in PAIRS) and IMAGES == [(2, "true"), (3, "false")] and all(p in R for p in IMAGES)

H = 2.2
ROW = 0.38
ALT = ("Two panels. Left: a column of the numerals 0 to 4 of the type Nat and a column of true and false of the type "
       "Bool, with lines for the relation R: 0, 2 and 4 are joined to true, 1 and 3 to false. Right: the same "
       "columns and lines in grey. Arrows marked succ go from 1 to 2 and from 2 to 3, and arrows marked not go from "
       "false to true and from true to false. Dashed lines join 2 to true and 3 to false: the images of the related "
       "pairs (1, false) and (2, true) are related again.")


def ny(n):
    return H - 0.35 - ROW * n


def by(b):
    return ny(1) if b == "true" else ny(3)


def panel(c, x0, faded):
    xb, xc = x0 + 0.35, x0 + 1.45
    c.text((xb, H - 0.08), "Nat", pos="center", size="footnotesize", color="muted")
    c.text((xc, H - 0.08), "Bool", pos="center", size="footnotesize", color="muted")
    for n, b in R:
        c.segment((xb, ny(n)), (xc, by(b)), color="light" if faded else "series1", width=0.6)
    for n in NUMS:
        c.point((xb, ny(n)), r=1.6)
        c.label((xb - 0.08, ny(n)), rf"\overline{{{n}}}", pos="left", size="footnotesize", gap=0)
    for b in BOOLS:
        c.point((xc, by(b)), r=1.6)
        c.label((xc + 0.08, by(b)), rf"\mathrm{{{b}}}", pos="right", size="footnotesize", gap=0)
    return xb, xc


def arc(c, p, q, bulge, color):
    """An arrow from p to q along a quadratic Bézier curve, whose middle lies at the signed distance bulge across."""
    ctrl = ((p[0] + q[0]) / 2 + 2 * bulge, (p[1] + q[1]) / 2)
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * ctrl[0] + t * t * q[0],
            (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * ctrl[1] + t * t * q[1]) for t in (k / 24 for k in range(25))]
    c.path(pts, arrow="->", color=color, width=0.6)
    return pts[12]


@figure("f7-sysf-relation", size=(FULL, H), alt=ALT)
def relation(c):
    c.view(0, FULL, 0, H)
    panel(c, 0.2, False)
    c.text((1.1, 0.08), "a relation $R$", pos="center", size="footnotesize", color="muted")
    xb, xc = panel(c, 2.75, True)
    for (n, b), (n2, b2) in zip(PAIRS, IMAGES):
        m = arc(c, (xb - 0.32, ny(n) - 0.05), (xb - 0.32, ny(n2) + 0.05), -0.15, "series2")
        c.label((m[0] - 0.03, m[1]), r"\mathrm{succ}", pos="left", size="scriptsize", color="series2", gap=0)
        c.segment((xb, ny(n2)), (xc, by(b2)), color="series1", width=0.8, dash="dashed")
    t, f = (xc + 0.5, by("true")), (xc + 0.5, by("false"))
    arc(c, (f[0], f[1] + 0.06), (t[0], t[1] - 0.06), 0.12, "series3")
    m2 = arc(c, (t[0] + 0.06, t[1] - 0.02), (f[0] + 0.06, f[1] + 0.02), 0.3, "series3")
    c.label((m2[0] + 0.03, m2[1]), r"\mathrm{not}", pos="right", size="scriptsize", color="series3", gap=0)
    c.text((xb + 0.55, 0.08), "$(\\mathrm{succ}, \\mathrm{not})$ keeps $R$", pos="center", size="footnotesize",
           color="muted")
