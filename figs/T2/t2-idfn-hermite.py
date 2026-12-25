"""T2, Chapter 3, fig:idfn-hermite. Two bases of the ideal (2 + sqrt(-5)) of Z[sqrt(-5)].

Left: g = 2 + s and g s = -5 + 2s. Right: 2 + s and 9, the basis of the Hermite normal form. The program checks that both
determinants are 9 and that both bases span the multiples of g.
"""

import math

from mhb.figlib import FULL, figure

S = math.sqrt(5)
G, GS, NINE = (2, 1), (-5, 2), (9, 0)


def multiple(x, y):
    """(x + y s)(2 - s)/9 has integer coordinates."""
    return (2 * x + 5 * y) % 9 == 0 and (2 * y - x) % 9 == 0


def spanned(u, v, x, y):
    det = u[0] * v[1] - u[1] * v[0]
    return (x * v[1] - y * v[0]) % det == 0 and (u[0] * y - u[1] * x) % det == 0


for u, v in ((G, GS), (G, NINE)):
    assert abs(u[0] * v[1] - u[1] * v[0]) == 9
    assert all(spanned(u, v, x, y) == multiple(x, y) for x in range(-20, 21) for y in range(-20, 21))
assert (2 * 0 - 5 * 1, 2 * 1) == GS                      # (2 + s)s = -5 + 2s

ALT = ("Two panels at one scale with the points of Z[sqrt(-5)] in grey and the ideal in colour. Left: the shaded cell "
       "with the sides 2 + sqrt(-5) and -5 + 2 sqrt(-5), a rectangle. Right: the shaded cell with the sides "
       "2 + sqrt(-5) and 9, a long flat parallelogram.")


@figure("t2-idfn-hermite", size=(FULL, 2.1), panels=2, alt=ALT)
def plot(*cs):
    data = ((G, GS, r"\gamma\sqrt{-5}", "above", (-6, 5)), (G, NINE, "9", "below", (-1, 12)))
    for c, (u, v, name, pos, (x0, x1)) in zip(cs, data):
        c.region([(0, 0), (u[0], u[1] * S), (u[0] + v[0], (u[1] + v[1]) * S), (v[0], v[1] * S)], color="accent")
        for y in range(-1 if v is NINE else 0, 4):
            for x in range(x0, x1 + 1):
                if multiple(x, y):
                    c.point((x, y * S), color="accent", r=1.9)
                else:
                    c.point((x, y * S), color="muted", r=0.8)
        for w in (u, v):
            c.arrow((0, 0), (w[0], w[1] * S), color="ink", width=0.8)
        c.label((0, 0), "0", pos="below", size="footnotesize")
        c.label((u[0], u[1] * S), r"\gamma" if v is GS else r"2 + \sqrt{-5}", pos="above", size="footnotesize")
        c.label((v[0], v[1] * S), name, pos=pos, size="footnotesize")
