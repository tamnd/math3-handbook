"""F10, Chapter 5, fig:etop-recursion. The equations of a natural numbers object, and why FinSet has none.

Left: the diagram of h 0 = x and h s = f h. Right: X = {0, 1, 2, 3}, x = 0 and f(i) = min(i + 1, 3). The program
computes h(n) = f^n(0) for n up to 9, checks h(0) = x and h(n + 1) = f(h(n)), and checks that h takes the four
values 0, 1, 2, 3 on n = 0, 1, 2, 3. So no set with fewer than 4 elements can serve as N for this X, and the same
argument with k + 1 values works for each finite set.
"""

from mhb.figlib import FULL, figure

XS = [0, 1, 2, 3]


def f(i):
    return min(i + 1, 3)


H = [0]
for _ in range(9):
    H.append(f(H[-1]))
assert H[0] == 0 and all(H[n + 1] == f(H[n]) for n in range(9))
assert H[:4] == [0, 1, 2, 3] and len(set(H)) == 4

ALT = ("Two panels. In the first, a diagram: 1 with an arrow 0 to N, and N with an arrow s to a second N. Downward "
       "arrows h go from both copies of N to two copies of X, joined by an arrow f, and a slanted arrow x goes from "
       "1 to the first X. In the second, ten dots for 0 to 9 in a top row and four dots for 0 to 3 in a bottom row. "
       "Arrows send 0, 1, 2 to 0, 1, 2 and all of 3 to 9 to 3.")


@figure("f10-etop-recursion", size=(FULL * 0.95, 1.7), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def recursion(a, b):
    a.view(-0.4, 4.4, -0.4, 1.9)
    a.label((0, 1.5), "1", pos="center")
    a.label((2, 1.5), "N", pos="center")
    a.label((4, 1.5), "N", pos="center")
    a.label((2, 0), "X", pos="center")
    a.label((4, 0), "X", pos="center")
    a.arrow((0.25, 1.5), (1.75, 1.5), label="0", pos="above", at=0.5)
    a.arrow((2.25, 1.5), (3.75, 1.5), label="s", pos="above", at=0.5)
    a.arrow((2, 1.28), (2, 0.22), label="h", pos="left", at=0.5, color="accent")
    a.arrow((4, 1.28), (4, 0.22), label="h", pos="right", at=0.5, color="accent")
    a.arrow((0.2, 1.33), (1.75, 0.15), label="x", pos="below left", at=0.5)
    a.arrow((2.25, 0), (3.75, 0), label="f", pos="below", at=0.5)
    a.caption = "$h 0 = x$, $h s = f h$"
    b.view(-0.6, 9.6, -0.8, 2.0)
    for n, v in enumerate(H):
        b.point((n, 1.5), label=str(n), pos="above", size="footnotesize")
        q = (1.0 + 2.0 * v, 0.0)
        b.arrow((n, 1.38), (q[0], 0.12), color="accent" if n < 4 else "muted", width=0.5)
    for i in XS:
        b.point((1.0 + 2.0 * i, 0.0), label=str(i), pos="below", size="footnotesize")
    b.caption = "$h(n) = \\min(n, 3)$ on $\\mathbb{N}$ up to $9$"
