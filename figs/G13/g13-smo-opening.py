"""G13, Chapter 10, fig:smo-opening. The graph of x^3 + 2x + 1 over F_5 and its tangent line at (2, 3).

The program finds the slope with numbers a + b*eps whose eps has the square 0, as the program of the chapter does.
"""

from mhb.figlib import figure, tint

P, AT = 5, 2


def dual_mul(a, b):
    return a[0] * b[0] % P, (a[0] * b[1] + a[1] * b[0]) % P


def value(x):
    cube = dual_mul(dual_mul(x, x), x)
    return (cube[0] + 2 * x[0] + 1) % P, (cube[1] + 2 * x[1]) % P


GRAPH = [(x, value((x, 0))[0]) for x in range(P)]
Y0, SLOPE = value((AT, 1))
LINE = [(x, (Y0 + SLOPE * (x - AT)) % P) for x in range(P)]
MEET = sorted(set(GRAPH) & set(LINE))
assert (Y0, SLOPE) == (3, 4) and LINE == [(x, 4 * x % P) for x in range(P)] and MEET == [(1, 4), (2, 3)]
ALT = ("A square grid of 25 points with the coordinates 0 to 4. Filled points show the graph of x cubed plus 2x plus 1 over the "
       "field with 5 elements: (0,1), (1,4), (2,3), (3,4), (4,3). Rings show the points of the tangent line y = 4x: (0,0), (1,4), "
       "(2,3), (3,2), (4,1). The point (2,3) has both marks, and so has (1,4).")


@figure("g13-smo-opening", size=(3.75, 2.5), alt=ALT)
def opening(c):
    c.grid(0, 4, 0, 4)
    for x in range(P):
        c.label((x, -0.22), str(x), pos="below", size="footnotesize", color="muted")
        c.label((-0.22, x), str(x), pos="left", size="footnotesize", color="muted")
    for p in LINE:
        c.circle(p, 0.2, color="accent", width=1.0, fill=tint("accent", 0.85))
    for p in GRAPH:
        c.point(p, color="ink", r=2.6)
    c.label((AT + 0.5, Y0 + 0.4), "(2, 3)", pos="center", size="footnotesize")
    c.circle((5.0, 3.0), 0.2, color="accent", width=1.0, fill=tint("accent", 0.85))
    c.label((5.3, 3.0), "y = 4x", pos="right", size="footnotesize")
    c.point((5.0, 2.0), color="ink", r=2.6)
    c.label((5.3, 2.0), "y = x^3 + 2x + 1", pos="right", size="footnotesize")
