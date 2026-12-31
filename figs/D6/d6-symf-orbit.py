"""D6, Chapter 2, fig:symf-orbit. The six monomials of m_21(x1, x2, x3) and the transpositions (1 2) and (2 3).

The program builds the orbit of the exponent (2, 1, 0) under S_3, checks that it has six elements, and that the
graph of the two transpositions on it is one cycle of length 6, which it draws as a hexagon.
"""

from itertools import permutations
from math import cos, pi, sin

from mhb.figlib import FULL, figure, style, tint

ORBIT = sorted(set(permutations((2, 1, 0))), reverse=True)
assert len(ORBIT) == 6


def swap(e, i, j):
    e = list(e)
    e[i], e[j] = e[j], e[i]
    return tuple(e)


CYCLE = [(2, 1, 0)]
for step in range(5):
    i, j = ((0, 1), (1, 2))[step % 2]
    CYCLE.append(swap(CYCLE[-1], i, j))
assert sorted(CYCLE) == sorted(ORBIT) and swap(CYCLE[-1], 1, 2) == CYCLE[0]


def name(e):
    out = []
    for i, a in enumerate(e):
        if a == 2:
            out.insert(0, f"x_{i + 1}^2")
        elif a == 1:
            out.append(f"x_{i + 1}")
    return " ".join(out)


R = 1.0
AT = [(R * 1.5 * cos(pi / 2 + k * pi / 3), R * sin(pi / 2 + k * pi / 3)) for k in range(6)]

ALT = ("Six monomials at the corners of a hexagon: x1 squared x2 at the top, then going around: x2 squared x1, "
       "x3 squared x1, x3 squared x2, x2 squared x3, x1 squared x3. The sides are labelled (1 2) and (2 3) in turn. "
       "The top monomial x1 squared x2 is marked.")


@figure("d6-symf-orbit", size=(FULL * 0.6, 2.4), alt=ALT)
def orbit(c):
    for k in range(6):
        p, q = AT[k], AT[(k + 1) % 6]
        c.segment(p, q, color="muted", width=style.CONSTR)
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        n = (mid[0] ** 2 + mid[1] ** 2) ** 0.5
        mid = (mid[0] * (1 + 0.2 / n), mid[1] * (1 + 0.2 / n))
        c.label(mid, ("(1\\,2)", "(2\\,3)")[k % 2], pos="center", size="footnotesize", color="muted")
    for k, e in enumerate(CYCLE):
        x, y = AT[k]
        on = e == (2, 1, 0)
        c.rounded_rect(x - 0.36, y - 0.15, x + 0.36, y + 0.15, 0.06, fill=tint("accent", 0.55) if on else "white",
                       color="accent" if on else "ink", width=style.CTRL)
        c.label((x, y), name(e), pos="center", size="small")
