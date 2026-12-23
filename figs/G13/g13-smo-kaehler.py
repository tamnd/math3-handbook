"""G13, Chapter 10, fig:smo-kaehler. A derivation factors through the universal derivation.

The program checks the rule of a derivation and the factorization for B = Z[x], M = B and D = x^2 * d/dx.
"""

from mhb.figlib import figure


def times(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] += a * b
    return out


def ddx(f):
    return [i * a for i, a in enumerate(f)][1:] or [0]


def D(f):                                            # h is the multiplication with h(dx) = x^2
    return times([0, 0, 1], ddx(f))


def plus(f, g):
    n = max(len(f), len(g))
    return [(f[i] if i < len(f) else 0) + (g[i] if i < len(g) else 0) for i in range(n)]


F, G = [1, -2, 0, 3], [4, 0, 5]
assert D(times(F, G)) == plus(times(F, D(G)), times(G, D(F))) and D([7]) == [0, 0, 0]
ALT = ("A triangle of arrows. The arrow d goes from B to the module of differentials of B over A, and sends b to db. The arrow h "
       "goes down from this module to M, and sends db to D(b). The arrow D goes from B straight to M.")


@figure("g13-smo-kaehler", size=(4.0, 1.7), alt=ALT)
def kaehler(c):
    b, om, m = (0.0, 1.7), (3.4, 1.7), (3.4, 0.0)
    c.label(b, "B", pos="center")
    c.label(om, r"\Omega_{B/A}", pos="center")
    c.label(m, "M", pos="center")
    c.arrow((0.3, 1.7), (2.8, 1.7), width=0.8)
    c.arrow((3.4, 1.38), (3.4, 0.3), color="accent", width=1.0, dash="dashed")
    c.arrow((0.25, 1.52), (3.1, 0.12), width=0.8)
    c.label((1.55, 1.7), "d", pos="above", gap=3)
    c.label((3.4, 0.84), "h", pos="left", gap=4, color="accent")
    c.label((1.6, 0.86), "D", pos="below left", gap=3)
    c.label((-0.75, 1.7), "b", pos="center", color="muted")
    c.label((4.55, 1.7), "db", pos="center", color="muted")
    c.label((4.55, 0.0), "D(b)", pos="center", color="muted")
    c.arrow((4.55, 1.38), (4.55, 0.3), color="muted", width=0.6)
