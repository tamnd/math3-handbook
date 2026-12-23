"""T5, Chapter 1, fig:labs-opening. The orders of (t^2 - 1)/t^3 at the points of the line and at infinity.

The orders are computed from the coefficients of the numerator and the denominator. The program checks that they add up
to 0.
"""

from mhb.figlib import FULL, figure

G, H = [-1, 0, 1], [0, 0, 0, 1]  # t^2 - 1 and t^3, the constant term first


def zeros(p, a):
    """The multiplicity of the zero a of p."""
    n = 0
    while sum(c * a ** i for i, c in enumerate(p)) == 0:
        q, r = [], 0
        for c in reversed(p):
            r = r * a + c
            q.append(r)
        p, n = q[-2::-1], n + 1
    return n


ORDERS = {a: zeros(G, a) - zeros(H, a) for a in (-1, 0, 1)}
INFINITY = len(H) - len(G)
assert ORDERS == {-1: 1, 0: -3, 1: 1} and INFINITY == 1
assert sum(ORDERS.values()) + INFINITY == 0

ALT = ("A horizontal line with the points minus 1, 0, 1 and, after a gap, infinity. Bars of height 1 stand above minus "
       "1, 1 and infinity. A bar of depth 3 hangs below 0.")


@figure("t5-labs-opening", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.7, 4.3, -3.6, 1.9)
    c.segment((-2.5, 0), (2.4, 0), color="ink", width=0.9)
    c.segment((2.4, 0), (2.9, 0), color="muted", width=0.9, dash="dashed")
    c.segment((2.9, 0), (3.7, 0), color="ink", width=0.9)
    places = [(a, a, str(a)) for a in ORDERS] + [("inf", 3.3, r"\infty")]
    for key, x, name in places:
        n = INFINITY if key == "inf" else ORDERS[key]
        for i in range(abs(n)):
            y0, y1 = (i, i + 1) if n > 0 else (-i, -i - 1)
            c.polygon([(x - 0.13, y0), (x + 0.13, y0), (x + 0.13, y1), (x - 0.13, y1)], fill="accent" if n < 0 else "white",
                      color="accent", width=0.9)
        c.label((x, n), f"{n:+d}" if n > 0 else str(n), pos="above" if n > 0 else "below", size="footnotesize",
                color="accent", gap=3)
        c.label((x, 0), name, pos="below" if n > 0 else "above", size="footnotesize", gap=4)
