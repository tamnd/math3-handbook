"""A15, Chapter 5, fig:fusn-control. The proof that N_G(P) controls fusion for an abelian P, with P a Sylow 3-subgroup of A_7."""

from mhb.figlib import WIDE, figure, tint


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def cyc(*cycles):
    p = list(range(7))
    for c in cycles:
        for a, b in zip(c, c[1:] + c[:1]):
            p[a - 1] = b - 1
    return tuple(p)


def conj(g, x):
    return mul(g, mul(x, inv(g)))


x, y, g, c0 = cyc([1, 2, 3]), cyc([4, 5, 6]), cyc([1, 4, 7, 3, 6, 2, 5]), cyc([1, 3, 7])
n = mul(c0, g)
P = {mul(a, b) for a in (cyc(), x, mul(x, x)) for b in (cyc(), y, mul(y, y))}
assert conj(g, x) == y and conj(g, y) == cyc([7, 1, 2]) and conj(c0, y) == y
assert {conj(n, u) for u in P} == P and conj(n, x) == y and {conj(g, u) for u in P} != P
ALT = ("Three boxes. On the left P with the elements x = (1 2 3) and y = (4 5 6). On the right, in a large frame with the name C_G(y), above the group "
       "g P g inverse with the elements y = g x g inverse and g y g inverse, and below again P with y = n x n inverse and n y n inverse. An arrow g goes from the left box to the upper right box, an "
       "arrow c from there down to the lower right box, and an arrow n = cg from the left box to the lower right box.")


def box(c, at, name, names, side):
    X, Y = at
    c.rounded_rect(X - 1.45, Y - 0.72, X + 1.45, Y + 0.72, 0.15, color="ink", width=0.8, fill="white")
    c.label((X + side * 1.45, Y + 0.72), name, pos="above left" if side > 0 else "above right", size="small", gap=1.5)
    for k, t in enumerate(names):
        yy = Y + 0.32 - 0.64 * k
        c.point((X - 1.05, yy), color="accent" if k == 0 else "muted", r=2.4)
        c.label((X - 0.9, yy), t, pos="right", size="small", color="ink")


@figure("a15-fusn-control", size=(WIDE, 2.9), alt=ALT)
def control(c):
    c.rounded_rect(4.0, -1.35, 7.9, 4.15, 0.25, color="muted", width=0.8, fill=tint("accent", 0.9))
    c.label((7.9, 4.15), "C_G(y)", pos="above left", size="small")
    box(c, (0, 1.2), "P", ("x = (1\\ 2\\ 3)", "y = (4\\ 5\\ 6)"), -1)
    box(c, (6, 2.7), "gPg^{-1}", ("y = gxg^{-1}", "gyg^{-1}"), 1)
    box(c, (6, -0.3), "P", ("y = nxn^{-1}", "nyn^{-1}"), 1)
    c.arrow((1.6, 1.5), (4.4, 2.7), color="ink", width=1.1)
    c.label((2.75, 2.25), "g", pos="above", size="small")
    c.arrow((5.3, 1.9), (5.3, 0.52), color="ink", width=1.1)
    c.label((5.2, 1.2), "c", pos="left", size="small")
    c.arrow((1.6, 0.9), (4.4, -0.3), color="accent", width=1.4)
    c.label((2.75, 0.15), "n = cg", pos="below", size="small", color="accent")
