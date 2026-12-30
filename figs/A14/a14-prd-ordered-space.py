"""A14, Chapter 4, fig:prd-ordered-space. The Priestley space omega + 1, with the points n at 4n/(n + 1) and omega at 4,
 and the clopen up-sets [2, omega] and [4, omega] marked by braces. Checked: the points increase to 4, so they
converge to omega; each marked set is {n, n + 1, ...} together with omega, an up-set that misses finitely many
points, so it is open, and its complement is finite, so it is closed."""

from mhb.figlib import figure

XS = [4 * n / (n + 1) for n in range(16)]
assert all(a < b for a, b in zip(XS, XS[1:])) and XS[-1] < 4

ALT = ("Dots on a line, the first six labelled 0 to 5, closer and closer together, ending at a last dot labelled "
       "omega. A lower brace spans the dots from 4 to omega and is labelled [4, omega]. A higher brace spans the "
       "dots from 2 to omega and is labelled [2, omega].")


@figure("a14-prd-ordered-space", size=(3.8, 1.3), alt=ALT)
def ordered_space(c):
    c.segment((0, 0), (4, 0), color="muted", width=0.4)
    for n, x in enumerate(XS):
        c.point((x, 0), str(n) if n < 6 else None, pos="below", r=1.3, size="scriptsize")
    c.point((4, 0), r"\omega", pos="below", r=1.7, color="accent", size="scriptsize")
    c.brace((XS[4] - 0.05, 0.12), (4.05, 0.12), r"[4, \omega]", size="scriptsize")
    c.brace((XS[2] - 0.05, 0.62), (4.05, 0.62), r"[2, \omega]", size="scriptsize")
