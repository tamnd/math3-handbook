"""A10, Chapter 10, fig:grss-two-pages. The two second pages in the proof of the theorem of Grothendieck."""

from mhb.figlib import FULL, figure

LEFT = {(p, 0) for p in range(4)}
RIGHT = {(p, q) for p in range(4) for q in range(4)}
assert all(sum(p + q == n for p, q in LEFT) == 1 and sum(p + q == n for p, q in RIGHT) == n + 1 for n in range(4))

ALT = ("Two grids of places with p and q from 0 to 3. In the left grid only the row q equal to 0 has colored dots, and all "
       "other places have the entry 0. Below it stands: H p of G F of I, which is R p of the composite at A. In the "
       "right grid every place has a black dot. Below it stands: R p G of R q F of A.")
OX = 6.6


@figure("a10-grss-two-pages", size=(FULL, 2.5), alt=ALT)
def two_pages(c):
    for ox, on in ((0, LEFT), (OX, RIGHT)):
        for p in range(4):
            for q in range(4):
                if (p, q) in on:
                    c.point((ox + 1.2 * p, q), r=2.8, color="ink" if ox else "accent")
                else:
                    c.label((ox + 1.2 * p, q), "0", pos="center", color="muted", size="footnotesize")
            c.label((ox + 1.2 * p, -0.55), str(p), pos="center", size="footnotesize")
            c.label((ox - 0.65, p), str(p), pos="center", size="footnotesize")
        c.label((ox + 4.2, -0.55), "p", pos="center")
        c.label((ox - 0.65, 3.55), "q", pos="center")
    c.label((1.8, -1.3), r"{}^{I}E_2^{p,0} = R^p(GF)(A)", pos="center", size="small")
    c.label((OX + 1.8, -1.3), r"{}^{II}E_2^{p,q} = (R^pG)(R^qF(A))", pos="center", size="small")
