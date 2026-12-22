"""D4, Chapter 11, fig:drnd-polynomials. The polynomial sample space of thm:drnd-polynomial-space for p = 5, k = 2.

The space is the set of the 25 lines f(x) = a_0 + a_1 x over F_5, one for each pair (a_0, a_1). Panel (a) draws the
5 lines with f(1) = 2 as the points (x, f(x)) for x = 0, ..., 4, joined in order. Panel (b) counts, for each pair
(u, v) in F_5^2, the lines with f(1) = u and f(3) = v. The program checks that there are 5 lines with f(1) = 2, that
at each other point x they take each value once, and that each of the 25 counts is 1.
"""

from itertools import product

from mhb.figlib import FULL, figure, style

P = 5
LINES = list(product(range(P), repeat=2))


def f(line, x):
    return (line[0] + line[1] * x) % P


THROUGH = [ln for ln in LINES if f(ln, 1) == 2]
COUNT = {(u, v): sum(1 for ln in LINES if (f(ln, 1), f(ln, 3)) == (u, v)) for u in range(P) for v in range(P)}

assert len(LINES) == 25 and len(THROUGH) == 5
assert all(sorted(f(ln, x) for ln in THROUGH) == list(range(P)) for x in range(P) if x != 1)
assert all(n == 1 for n in COUNT.values()) and len(COUNT) == 25

ALT = ("Two panels. (a) Five broken lines over the points x = 0 to 4, with values from 0 to 4. All five pass through "
       "the value 2 at x = 1, and at each other x they take the five values 0 to 4, one each. (b) A 5 by 5 grid with "
       "the axes u and v from 0 to 4; each of the 25 cells holds the number 1.")


@figure("d4-drnd-polynomials", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def polynomials(a, b):
    a.axes(0, 4.4, 0, 4.4, xlabel="x", ylabel="", xticks=range(5), yticks=range(5))
    for i, ln in enumerate(THROUGH):
        pts = [(x, f(ln, x)) for x in range(P)]
        a.polyline(pts, color=f"series{i + 1}", width=style.VECTOR, dash=style.SERIES_DASH[i])
        for q in pts:
            a.point(q, color=f"series{i + 1}", r=1.6)
    a.caption = r"$f(1) = 2$"
    b.axes(0, 5.2, 0, 5.2, xlabel="u", ylabel="v", xticks=[k + 0.5 for k in range(5)],
           yticks=[k + 0.5 for k in range(5)], xticklabels=[str(k) for k in range(5)],
           yticklabels=[str(k) for k in range(5)], zero="")
    b.grid(0, 5, 0, 5, 1.0)
    for (u, v), n in COUNT.items():
        b.label((u + 0.5, v + 0.5), str(n), pos="center", size="footnotesize")
    b.caption = r"$(f(1), f(3))$"
