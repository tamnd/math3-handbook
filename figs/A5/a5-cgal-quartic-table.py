"""A5, Chapter 10, fig:cgal-quartic-table. How the resolvent cubic and the discriminant decide the group of an
irreducible quartic, with one example at each leaf.

The examples and their data are those of the chapter (and of the Go package galoisgroup): x^4 - x - 1 has R
irreducible and Delta = -283, so S_4; x^4 + 8x + 12 has R irreducible and Delta = 576^2, so A_4; x^4 + 1 has R =
x(x - 2)(x + 2), so V_4; x^4 - 4x^2 + 2 has one rational root of R and is C_4; x^4 - 2 has one rational root and is
D_4. The program recomputes R and Delta from the coefficients and checks the number of rational roots of R.
"""

from mhb.figlib import figure


def resolvent(a, b, c, d):
    """x^4 + a x^3 + b x^2 + c x + d -> the coefficients of x^3 - b x^2 + (ac - 4d) x - (a^2 d - 4bd + c^2)."""
    return (1, -b, a * c - 4 * d, -(a * a * d - 4 * b * d + c * c))


def rational_roots(p):
    # p monic with integer coefficients: its rational roots are integers of size at most 1 + max |coefficient|
    m = 1 + max(abs(t) for t in p[1:])
    return [r for r in range(-m, m + 1) if r ** 3 + p[1] * r * r + p[2] * r + p[3] == 0]


def disc3(p):
    _, b, c, d = p
    return b * b * c * c - 4 * c ** 3 - 4 * b ** 3 * d - 27 * d * d + 18 * b * c * d


EX = {"S4": (0, 0, -1, -1), "A4": (0, 0, 8, 12), "V4": (0, 0, 0, 1), "C4": (0, -4, 0, 2), "D4": (0, 0, 0, -2)}
NROOTS = {"S4": 0, "A4": 0, "V4": 3, "C4": 1, "D4": 1}
DISC = {"S4": -283, "A4": 576 ** 2, "V4": 256, "C4": 2048, "D4": -2048}
for g, f in EX.items():
    R = resolvent(*f)
    assert len(rational_roots(R)) == NROOTS[g], g
    assert disc3(R) == DISC[g], g

ALT = ("A decision tree. At the top: f an irreducible quartic with resolvent cubic R and discriminant Delta. Three "
       "branches by the number of rational roots of R. No rational root: if Delta is a square the group is A_4, of order "
       "12, for example x to the 4 plus 8x plus 12; otherwise S_4, of order 24, for example x to the 4 minus x "
       "minus 1. Three roots: V_4, of order 4, for example x to the 4 plus 1. One root: if f factors over Q of the "
       "square root of Delta the group is C_4, of order 4, for example x to the 4 minus 4x squared plus 2; otherwise D_4, of "
       "order 8, for example x to the 4 minus 2.")

W, HB = 1.05, 0.28


def box(c, x, y, text, w=W, color="ink"):
    c.rounded_rect(x - w, y - HB, x + w, y + HB, 0.12, color=color, width=0.6)
    c.label((x, y), text, pos="center", size="scriptsize", color=color)


def leaf(c, x, y, g, n, ex):
    box(c, x, y, rf"{g}\ ({n})", w=0.55, color="accent")
    c.label((x, y - 0.55), ex, pos="center", size="scriptsize", color="muted")


def edge(c, p, q, lab=None, side="left", dx=0.0):
    c.arrow((p[0], p[1] - HB), (q[0], q[1] + HB), color="muted", width=0.6)
    if lab:
        m = ((p[0] + q[0]) / 2 + dx, (p[1] + q[1] - 0.02) / 2)
        c.label(m, lab, pos=side, size="scriptsize", color="muted")


@figure("a5-cgal-quartic-table", size=(5.3, 2.9), alt=ALT)
def tree(c):
    top, mid, low = (0, 3.0), 1.75, 0.45
    box(c, *top, r"f\text{ irreducible};\ R,\ \Delta", w=1.25)
    m0, m3, m1 = (-3.0, mid), (0, mid), (3.0, mid)
    box(c, *m0, r"\text{no rational root of }R")
    box(c, *m3, r"\text{3 rational roots of }R")
    box(c, *m1, r"\text{1 rational root of }R")
    for m in (m0, m3, m1):
        edge(c, top, m)
    l1, l2 = (-3.9, low), (-2.1, low)
    edge(c, m0, l1, r"\Delta\text{ not a square}", "left", dx=-0.1)
    edge(c, m0, l2, r"\Delta\text{ a square}", "right")
    leaf(c, *l1, "S_4", 24, r"x^4-x-1")
    leaf(c, *l2, "A_4", 12, r"x^4+8x+12")
    lv = (0, low)
    edge(c, m3, lv)
    leaf(c, *lv, "V_4", 4, r"x^4+1")
    r1, r2 = (2.1, low), (3.9, low)
    edge(c, m1, r1, r"f\text{ factors over }\mathbb{Q}(\sqrt{\Delta})", "left", dx=-0.12)
    edge(c, m1, r2, r"\text{otherwise}", "right")
    leaf(c, *r1, "C_4", 4, r"x^4-4x^2+2")
    leaf(c, *r2, "D_4", 8, r"x^4-2")
