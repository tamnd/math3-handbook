"""S17, Chapter 9, fig:rrt-search (03-rrt-search.md).

6x^3 - 11x^2 + 6x - 1: the candidates are +-1, +-1/2, +-1/3, +-1/6. The signs of the coefficients alternate, so
there is no negative root; the negative candidates are greyed. The roots are 1, 1/2 and 1/3.
"""
from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure

p = lambda x: 6 * x**3 - 11 * x**2 + 6 * x - 1
cands = [Fr(1, b) for b in (1, 2, 3, 6)]
assert all(p(-v) < 0 for v in cands)
assert [v for v in cands if p(v) == 0] == [1, Fr(1, 2), Fr(1, 3)]
TEX = {1: "1", 2: "\\tfrac{1}{2}", 3: "\\tfrac{1}{3}", 6: "\\tfrac{1}{6}"}


@figure("s17-rrt-search", size=(WIDE, 0.8), aspect="auto", alt="A number line from minus 1 to 1 with eight candidates: plus and minus 1, one half, one third and one sixth. The four negative candidates are grey, under a brace that says no negative roots. Of the positive ones, 1, one half and one third are filled as roots, and one sixth is hollow.")
def search(c):
    c.segment((-1.2, 0), (1.2, 0), color="ink", width=0.6)
    c.tick((0, 0), (0, 1))
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=4)
    for v in cands:
        b = v.denominator
        x = float(v)
        root = p(v) == 0
        c.point((x, 0), color="series1" if root else "ink", hollow=not root, r=2.4)
        c.label((x, 0), TEX[b], pos="below", size="footnotesize", gap=4)
        c.point((-x, 0), color="muted", hollow=True, r=2.4)
        c.label((-x, 0), "-" + TEX[b], pos="below", size="footnotesize", color="muted", gap=4)
    c.brace((-1.05, 0.06), (-0.12, 0.06), "\\text{no negative roots}", color="muted", size="footnotesize")
