"""G7, Chapter 8, fig:cdiv-gaps. The pole orders at the point at infinity of functions without other poles.

For the line the functions are the polynomials. For y^2 = h(x) with deg h = e odd they are A(x) + B(x)y, with pole orders
2 deg A and 2 deg B + e. The program lists the missing orders: none, 1, and 1 and 3.
"""

from mhb.figlib import WIDE, figure

N = 8
ROWS = [(r"\mathbb{P}^1", set(range(N + 1)), []),
        ("y^2 = x^3 - x", None, [1]),
        ("y^2 = x^5 - 1", None, [1, 3])]
for i, e in ((1, 3), (2, 5)):
    have = {2 * a for a in range(N)} | {2 * b + e for b in range(N)}
    ROWS[i] = (ROWS[i][0], {n for n in have if n <= N}, ROWS[i][2])
for _, have, gaps in ROWS:
    assert [n for n in range(N + 1) if n not in have] == gaps

ALT = ("Three rows of circles for the pole orders 0 to 8. In the first row all are filled. In the second row the circle at 1 "
       "is empty. In the third row the circles at 1 and 3 are empty.")


@figure("g7-cdiv-gaps", size=(WIDE * 0.95, 1.35), alt=ALT, aspect="auto")
def gaps(c):
    c.view(-3.6, N + 0.6, -2.5, 1.0)
    c.label((-0.8, 0.75), "n", pos="center", size="footnotesize")
    for n in range(N + 1):
        c.label((n, 0.75), str(n), pos="center", size="footnotesize")
    for i, (name, have, _) in enumerate(ROWS):
        c.label((-0.7, -i), name, pos="left", size="footnotesize")
        c.segment((-0.4, -i), (N + 0.4, -i), color="light", width=0.5)
        for n in range(N + 1):
            c.point((n, -i), color="accent" if n in have else "ink", hollow=n not in have, r=2.4)
