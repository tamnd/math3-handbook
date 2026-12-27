"""F8, Chapter 3, fig:ulpr-classes. From the members N_Delta of a class to an ultraproduct N and to M.

The program checks the step that gives the members on a finite case, propositional valuations of three letters in place
of structures: if v satisfies every sentence that holds in the whole class, then for each finite set of sentences that
are true under v some member of the class satisfies all of them.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure, tint

POINTS = list(product((0, 1), repeat=3))
SENTENCES = [frozenset(p for k, p in enumerate(POINTS) if n >> k & 1) for n in range(2 ** len(POINTS))]
CLASS = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
THEORY = [s for s in SENTENCES if all(p in s for p in CLASS)]
MODELS = [v for v in POINTS if all(v in s for s in THEORY)]
for v in MODELS:
    true = [s for s in SENTENCES if v in s]
    assert all(any(p in s and p in t for p in CLASS) for s, t in combinations(true, 2))

ALT = ("A region with the name C contains three points on the left, with the names N_Delta, N_Delta' and N_Delta''. "
       "Three arrows lead from them to one point N on the right inside the region, with the word ultraproduct. The "
       "point N is joined by a dashed line with the sign of elementary equivalence to a point M, which lies in the "
       "region too.")


@figure("f8-ulpr-classes", size=(FULL * 0.9, 1.75), alt=ALT)
def classes(c):
    c.rounded_rect(0, 0, 10.6, 3.5, 0.5, color="muted", width=0.7, fill=tint("accent", 0.93))
    c.label((0.3, 3.15), r"\mathcal{C}", pos="right", size="small", gap=0)
    n, m = (6.1, 1.6), (9.5, 1.6)
    for y, name in ((2.75, r"\mathfrak{N}_{\Delta}"), (1.6, r"\mathfrak{N}_{\Delta'}"),
                    (0.45, r"\mathfrak{N}_{\Delta''}")):
        p = (1.7, y)
        c.point(p, r=2.2)
        c.label(p, name, pos="left", size="footnotesize", gap=5)
        q = (n[0] - 0.17, n[1] + (y - n[1]) * 0.045)
        c.arrow((p[0] + 0.14, y + (n[1] - y) * 0.035), q, color="ink", width=0.7)
    c.text((5.0, 2.75), "ultraproduct", pos="center", size="footnotesize")
    c.point(n, r=2.6, color="accent")
    c.label(n, r"\mathfrak{N}", pos="below", size="small", color="accent", gap=5)
    c.segment((n[0] + 0.2, n[1]), (m[0] - 0.2, m[1]), color="accent", width=0.9, dash="dashed")
    c.label(((n[0] + m[0]) / 2, n[1]), r"\equiv", pos="above", size="small", color="accent", gap=3)
    c.point(m, r=2.6, color="accent")
    c.label(m, r"\mathfrak{M}", pos="below", size="small", color="accent", gap=5)
