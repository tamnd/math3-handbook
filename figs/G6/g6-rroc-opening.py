"""G6, Chapter 6, fig:rroc-opening. The dimension l(np) for three surfaces, and the line n + 1 - g.

(a) The sphere: l = n + 1. (b) A torus: l(0) = 1 and l = n for n >= 1. (c) y^2 = x^5 - 1 with p = infinity: the number
of the monomials x^i y^j with j <= 1 and 2i + 5j <= n. The dots start at n = 0. The bars join a dot to the line where
the distance is not 0. The program checks that this distance is l(K - np), with K = (2g - 2) p.
"""

from mhb.figlib import FULL, figure


def dim(g, n):
    """l(n p) for g = 0, 1, 2."""
    if n < 0:
        return 0
    if g == 0:
        return n + 1
    if g == 1:
        return max(n, 1)
    return sum(1 for i in range(n + 1) for j in (0, 1) if 2 * i + 5 * j <= n)


for g in (0, 1, 2):
    for n in range(-4, 12):
        assert dim(g, n) - dim(g, 2 * g - 2 - n) == n + 1 - g

ALT = ("Three panels with dots over the degrees 0 to 6 and a dashed line of slope 1. (a) All dots lie on the line. (b) "
       "The dot for degree 0 is one unit above the line, and the others are on it. (c) The dot for degree 0 is two "
       "units above the line, those for the degrees 1 and 2 are one unit above it, and the others are on it.")


@figure("g6-rroc-opening", size=(FULL, 1.75), panels=3, share=True, alt=ALT)
def plot(*axs):
    for g, ax in enumerate(axs):
        ax.axes(0, 7, -1, 7, xlabel="n", ylabel="l", xticks=[2, 4, 6], yticks=[2, 4, 6], over=0.6, zero="")
        ax.segment((0, 1 - g), (6, 7 - g), color="muted", width=0.8, dash="dashed")
        for n in range(7):
            y, low = dim(g, n), n + 1 - g
            if y != low:
                ax.segment((n, low), (n, y), color="ink", width=1.6)
            ax.point((n, y), r=2.0, color="accent")
        ax.label((5.2, 1.6), f"g = {g}", pos="center", size="footnotesize")
