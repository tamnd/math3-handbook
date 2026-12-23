"""G12, Chapter 4, fig:lcor-graph.

The subgroup with the slope 3/2 in R x U(1) and in U(1) x U(1), with angles in units of a full turn.

The program checks that the curve in the torus closes after two turns of the first angle and three turns of the second, and
that exactly two of its points lie over a point of the first circle.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

C = Q(3, 2)
assert min(n for n in range(1, 10) if (n * C).denominator == 1) == 2 and 2 * C == 3
X = Q(1, 2)
over = sorted({(C * (X + n)) % 1 for n in range(12)})
assert over == [Q(1, 4), Q(3, 4)]


def pieces(length):
    """The segments of y = C x mod 1 for x from 0 to length."""
    cuts = [n / C for n in range(int(C * length) + 1)] + [Q(length)]
    out = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        if b > a:
            n = int(C * (a + b) / 2)
            out.append(((a, C * a - n), (b, C * b - n)))
    return out


LONG = pieces(2)
assert len(LONG) == 3
ALT = ("On the left a strip of length 2 with three parallel segments of slope 3/2. One point of them is marked over the "
       "point 1/2. On the right a square with four pieces of the closed curve of slope 3/2. Two points are marked over 1/2.")
f = lambda p: (float(p[0]), float(p[1]))


@figure("g12-lcor-graph", size=(FULL, 2.0), panels=2, ratios=(1.75, 1.0), alt=ALT)
def graph(l, r):
    l.polygon([(0, 0), (2, 0), (2, 1), (0, 1)], fill=tint("ink", 0.96), color=None)
    l.path([(0, 1), (2.1, 1)], color="muted", width=0.5, dash="dashed")
    l.path([(0, 0), (2.18, 0)], color="ink", width=0.6, arrow="->")
    l.path([(0, 0), (0, 1)], color="ink", width=0.6)
    l.label((2.18, 0), "t", pos="above", gap=4)
    r.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], fill=tint("ink", 0.96), color=None)
    r.path([(1, 0), (1, 1), (0, 1)], color="muted", width=0.5, dash="dashed")
    r.path([(0, 1), (0, 0), (1, 0)], color="ink", width=0.6)
    for ax, ticks in ((l, (0, 1, 2)), (r, (0, 1))):
        for x in ticks:
            ax.label((x, 0), str(x), pos="below", gap=4, size="footnotesize")
        ax.label((0.5, 0), r"\tfrac12", pos="below", gap=4, size="footnotesize")
        ax.label((0, 1), "1", pos="left", gap=4, size="footnotesize")
        ax.path([(0.5, 0), (0.5, 1)], color="muted", width=0.5, dash="dashed")
    for p, q in LONG:
        l.path([f(p), f(q)], color="accent", width=1.4)
        # the same curve over the circle: the first angle modulo 1, cut at x = 1
        for a, b in ((0, 1), (1, 2)):
            u, v = max(p[0], Q(a)), min(q[0], Q(b))
            if v > u:
                g = lambda x: (float(x - a), float(p[1] + C * (x - p[0])))
                r.path([g(u), g(v)], color="accent", width=1.4)
    l.point((0.5, 0.75), r=2.2)
    for y in over:
        r.point((0.5, float(y)), r=2.2)
    l.caption, r.caption = r"$\mathbb{R} \times U(1)$", r"$U(1) \times U(1)$"
