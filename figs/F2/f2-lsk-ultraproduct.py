"""F2, Chapter 8, fig:lsk-ultraproduct. Structures A_0, A_1, ... in columns, two elements a and b of the product that
agree from column 3 on, and a sentence sigma that is false in columns 0 and 3 and true in the other columns.

The set ||sigma|| and the set where a and b agree have finite complements, so they lie in each ultrafilter that
is not principal (sec:lsk-ultraproducts). The program checks this for the columns drawn: the complements are
the finite sets {0, 3} and {0, 1, 2}.
"""

from mhb.figlib import FULL, figure

N = 7
TRUE = [i not in (0, 3) for i in range(N)]
A = [1.6, 0.9, 2.0, 1.3, 1.9, 1.0, 1.5]
B = [0.7, 2.1, 1.1, 1.3, 1.9, 1.0, 1.5]
agree = {i for i in range(N) if A[i] == B[i]}
assert {i for i in range(N) if not TRUE[i]} == {0, 3}
assert set(range(N)) - agree == {0, 1, 2}

ALT = ("Seven vertical columns labelled A 0 to A 6, then dots. A polyline in ink picks an element a in each column, and a "
       "dashed polyline in accent picks an element b. They differ in columns 0, 1 and 2 and agree from column 3 on, so "
       "[a] equals [b]. Under each column a mark shows whether sigma is true there: hollow in columns 0 and 3, filled "
       "elsewhere. A bar marks the set of columns where sigma is true; its complement is finite, so it lies in U, and "
       "the ultraproduct satisfies sigma.")

H_IN = 2.0


@figure("f2-lsk-ultraproduct", size=(FULL, H_IN), alt=ALT)
def ultraproduct(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx = 1.3, 1.25
    yb, yt = 1.35, H - 0.45
    xs = [x0 + i * dx for i in range(N)]
    for i, x in enumerate(xs):
        c.segment((x, yb), (x, yt), color="muted", width=0.5)
        c.label((x, yt), rf"\mathfrak{{A}}_{i}", pos="above", size="footnotesize")
    c.label((x0 + N * dx - 0.3, (yb + yt) / 2), r"\dots", pos="center", size="small")
    pa = [(x, yb + 0.1 + a) for x, a in zip(xs, A)]
    pb = [(x, yb + 0.1 + b) for x, b in zip(xs, B)]
    c.path(pa, color="ink", width=0.6)
    c.path(pb, color="accent", width=0.6, dash="dashed")
    for p in pa:
        c.point(p)
    for p in pb[:3]:
        c.point(p, color="accent")
    c.label(pa[0], r"a", pos="left", size="small")
    c.label(pb[0], r"b", pos="left", size="small", color="accent")
    c.label((0.05, 0.95), r"\sigma", pos="right", size="small", gap=0)
    for i, x in enumerate(xs):
        c.point((x, 0.95), hollow=not TRUE[i], color="accent" if TRUE[i] else "muted")
    for i in range(N):
        if TRUE[i]:
            c.segment((xs[i] - 0.4, 0.45), (xs[i] + 0.4, 0.45), color="accent", width=1.2)
    c.label((x0 + 4.5 * dx, 0.2), r"\|\sigma\| \in U", pos="center", size="footnotesize", color="accent")
    xr = x0 + N * dx + 0.25
    c.label((xr, yt - 0.35), r"[a] = [b]", pos="right", size="small", gap=0)
    c.text((xr, yt - 0.95), "agree from", pos="right", size="footnotesize", color="muted")
    c.text((xr, yt - 1.35), "column 3 on", pos="right", size="footnotesize", color="muted")
    c.label((xr, 0.95), r"\prod \mathfrak{A}_i / U \models \sigma", pos="right", size="footnotesize", gap=0,
            color="accent")
