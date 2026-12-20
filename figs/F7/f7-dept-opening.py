"""F7, Chapter 7, opening figure fig:dept-opening. Appending a vector of length 2 to one of length 3 gives one of length 5.

The lengths live in the types: append has the dependent type Π n m : Nat. Vec n → Vec m → Vec (n + m), so the type
of the result is computed from the arguments. The program builds the three vectors, checks that the result is the
two inputs one after the other and that its length is the sum the type promises.
"""

from mhb.figlib import FULL, figure

V, W = ["a", "b"], ["c", "d", "e"]
OUT = V + W
assert len(OUT) == len(V) + len(W) == 5 and OUT[: len(V)] == V and OUT[len(V):] == W
H = 1.4
S = 0.3
ALT = ("Left: a row of two cells a, b labelled Vec 2 and a row of three cells c, d, e labelled Vec 3. Arrows from both "
       "go to a row of five cells a, b, c, d, e labelled Vec (2 + 3), which is Vec 5. Below: the type of append, Pi n "
       "m : Nat dot Vec n to Vec m to Vec (n + m).")


def cells(c, x, y, xs, col):
    for i, s in enumerate(xs):
        c.rounded_rect(x + i * S, y - S / 2, x + (i + 1) * S, y + S / 2, 0.03, color=col, width=0.6)
        c.label((x + (i + 0.5) * S, y), s, pos="center", size="scriptsize")
    return x + len(xs) * S


@figure("f7-dept-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    x0, x1 = 0.75, 2.85
    ya, yb, yo = H - 0.3, H - 0.8, H - 0.55
    e1 = cells(c, x0, ya, V, "series1")
    e2 = cells(c, x0, yb, W, "series2")
    c.label((x0 - 0.05, ya), r"\mathrm{Vec}\,2", pos="left", size="scriptsize", color="series1")
    c.label((x0 - 0.05, yb), r"\mathrm{Vec}\,3", pos="left", size="scriptsize", color="series2")
    for i, s in enumerate(OUT):
        cells(c, x1 + i * S, yo, [s], "series1" if i < len(V) else "series2")
    c.arrow((e1 + 0.08, ya), (x1 - 0.08, yo + 0.06), color="muted", width=0.5)
    c.arrow((e2 + 0.08, yb), (x1 - 0.08, yo - 0.06), color="muted", width=0.5)
    c.label(((e2 + x1) / 2 + 0.05, yo), r"\mathrm{append}", pos="center", size="scriptsize", color="muted")
    c.label((x1 + len(OUT) * S + 0.05, yo), r"\mathrm{Vec}\,(2 + 3)", pos="right", size="scriptsize")
    c.label((FULL / 2, 0.18), r"\mathrm{append} : \Pi n\,m{:}\mathrm{Nat}.\ \mathrm{Vec}\,n \to \mathrm{Vec}\,m \to "
            r"\mathrm{Vec}\,(n + m)", pos="center", size="small")
