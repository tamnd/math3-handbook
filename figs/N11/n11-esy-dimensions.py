"""N11, Chapter 12, fig:esy-dimensions. The bounds n - 2 and n - 3 for the dimension of the singular set, n = 2, ..., 7."""

from mhb.figlib import FULL, figure

NS = range(2, 8)
UPPER = {n: n - 2 for n in NS}
SPHERE = {n: n - 3 for n in NS if n >= 3}       # for n = 2 the set is empty
assert UPPER[3] == 1 and SPHERE[3] == 0 and 2 not in SPHERE

ALT = ("Points over n = 2 to 7. The hollow points lie on the line n - 2, from 0 to 5. The filled points lie on the line "
       "n - 3, from 0 at n = 3 to 4 at n = 7.")


@figure("n11-esy-dimensions", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(1.4, 7.4, 0, 5.4, xlabel="n", ylabel=r"\dim S", origin=(1.4, 0), xticks=list(NS), yticks=range(1, 6),
           over=0.12)
    c.segment((2, 0), (7, 5), color="muted", width=0.7, dash="dashed")
    c.segment((3, 0), (7, 4), color="accent", width=0.7, dash="dashed")
    for n in NS:
        c.point((n, UPPER[n]), color="ink", hollow=True, r=2.6)
        if n in SPHERE:
            c.point((n, SPHERE[n]), color="accent", r=2.6)
    c.label((4.5, 2.5), "n - 2", pos="above left")
    c.label((5.5, 2.5), "n - 3", pos="below right", color="accent")
