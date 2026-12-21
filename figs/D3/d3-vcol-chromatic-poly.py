"""D3, Chapter 5, fig:vcol-chromatic-poly. Chromatic polynomials as functions of a real k.

The curves are P(C4, k) = (k - 1)^4 + (k - 1), P(C5, k) = (k - 1)^5 - (k - 1) and P(K4 - e, k) = k (k - 1)(k - 2)^2
on [-0.3, 2.8], cut at |P| = 1.5. All vanish at 0 and 1; P(C5) and P(K4 - e) vanish at 2 too, and P(K4 - e) touches 0 there. None has a
root in (0, 1). The method: the program checks each formula against the number of proper colorings with k colors,
k = 0..5, counted by trying all of them, and checks the sign of each curve on a grid of (0, 1).
"""

import itertools

from mhb.figlib import WIDE, figure, style  # noqa: F401


def count(n, edges, k):
    return sum(all(c[u] != c[v] for u, v in edges) for c in itertools.product(range(k), repeat=n))


CURVES = [
    ("C_4", 4, [(i, (i + 1) % 4) for i in range(4)], lambda k: (k - 1) ** 4 + (k - 1)),
    ("C_5", 5, [(i, (i + 1) % 5) for i in range(5)], lambda k: (k - 1) ** 5 - (k - 1)),
    ("K_4 - e", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], lambda k: k * (k - 1) * (k - 2) ** 2),
]
for _, n, edges, f in CURVES:
    assert all(count(n, edges, k) == f(k) for k in range(6))
    assert all(f(t / 100) * (-1) ** (n - 1) > 0 for t in range(1, 100))

ALT = ("Three curves on axes with k from about -0.3 to 2.8. All pass through 0 at k = 0 and k = 1. The curve for C4 "
       "stays above the axis after 1, the curve for C5 dips below between 1 and 2 and crosses at 2, and the curve for "
       "K4 minus an edge touches the axis at 2 and rises.")


@figure("d3-vcol-chromatic-poly", size=(WIDE * 0.8, 2.2), alt=ALT)
def chromatic_poly(c):
    c.axes(-0.3, 2.8, -1.5, 1.5, xlabel="k", ylabel="P(G, k)", xticks=[1, 2], yticks=[-1, 1], halo=True)
    for i, (name, _, _, f) in enumerate(CURVES):
        c.function(f, -0.3, 2.8, n=400, ymax=1.5, color=f"series{i + 1}", dash=style.SERIES_DASH[i])
    c.label((1.86, 1.45), "C_4", pos="left", color="series1")
    c.label((2.22, 1.5), "C_5", pos="above", color="series2")
    c.label((2.6, 1.45), "K_4 - e", pos="right", color="series3")
