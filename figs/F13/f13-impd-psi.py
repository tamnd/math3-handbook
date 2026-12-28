"""F13, Chapter 12, fig:impd-psi. The graph of the collapsing function up to Omega * 2, not to scale.
"""

from mhb.figlib import FULL, figure

K, L, E = 2.25, 3.35, 0.75                     # phi_2(0), phi_2(1) and epsilon_0, in the same scale on both axes
O, O2 = 5.3, 10.6                              # Omega and Omega * 2 on the lower axis
OL = O + L                                     # Omega + phi_2(1)


def rise(t, a, b):
    """From a to b for t from 0 to 1, a little bent."""
    return a + (b - a) * (1.25 * t - 0.25 * t * t)


FIRST = [(K * i / 40, rise(i / 40, E, K)) for i in range(41)]
SECOND = [(O + L * i / 40, rise(i / 40, K, L)) for i in range(41)]
assert all(y > x for x, y in FIRST[:-1]) and FIRST[-1] == (K, K) and SECOND[-1] == (OL, L) and K < L < O and OL < O2

HI = 2.15
ALT = ("A graph with the argument on the lower axis and the value on the left axis. Marks on the lower axis: 0, the first value of the function with index 2, Omega, Omega plus the second value of the function with index 2, and Omega times 2. "
       "Marks on the left axis: epsilon zero, and the first and the second value of the function with index 2. The colored graph begins at epsilon zero, rises above a dashed diagonal line and meets it at the first value of the function with index 2. "
       "From there it is a level line up to Omega. Then it rises again to the second value and is level up to Omega times 2, and after this it begins to rise once more.")


@figure("f13-impd-psi", size=(FULL, HI), alt=ALT)
def psi(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    x0, y0 = 1.25, 0.8
    c.arrow((x0, y0), (w - 0.1, y0), color="muted", width=0.6)
    c.arrow((x0, y0), (x0, h - 0.1), color="muted", width=0.6)

    def at(p):
        return x0 + p[0], y0 + p[1]

    for y, t in ((E, r"\varepsilon_0"), (K, r"\varphi_2(0)"), (L, r"\varphi_2(1)")):
        c.label((x0 - 0.12, y0 + y), t, pos="left", size="small", gap=0)
    for x, y, t in ((0, 0, "0"), (K, K, r"\varphi_2(0)"), (O, K, r"\Omega"), (OL, L, r"\Omega + \varphi_2(1)"), (O2, L, r"\Omega \cdot 2")):
        if y:
            c.segment(at((x, 0)), at((x, y)), color="muted", width=0.5, dash="dotted")
        c.label((x0 + x, y0 - 0.36), t, pos="center", size="small")
    c.segment(at((0, K)), at((K, K)), color="muted", width=0.5, dash="dotted")
    c.segment(at((0, L)), at((OL, L)), color="muted", width=0.5, dash="dotted")
    top = L + 0.45
    c.segment(at((0, 0)), at((top, top)), color="muted", width=0.7, dash="dashed")
    c.text(at((top + 0.1, top)), "diagonal", pos="right", size="footnotesize", color="muted", gap=0)
    c.curve([at(p) for p in FIRST + SECOND + [(O2, L), (O2 + 0.75, L + 0.32)]], width=1.6)
    for p in ((K, K), (O, K), (OL, L), (O2, L)):
        c.point(at(p), color="accent", r=2)
    c.label(at((O + 0.62 * L, L - 0.95)), r"\psi(\alpha)", pos="right", color="accent")
    c.label((w - 0.2, y0 - 0.3), r"\alpha", pos="center", size="small", color="muted")
