"""F8 Chapter 6, fig:rcfm-infinite. The order of R(t) in which t is larger than all real numbers.

In this order a rational function is positive if its value is positive for all large real t. The program checks the
order of the nine elements by their values at t = 10^6, which is large enough here.
"""

from mhb.figlib import FULL, figure

T = 10.0 ** 6
ELEMS = [("-1", lambda t: -1), ("0", lambda t: 0), ("1/t", lambda t: 1 / t), ("1", lambda t: 1), ("2", lambda t: 2),
         ("t", lambda t: t), ("t + 1", lambda t: t + 1), ("2t", lambda t: 2 * t), ("t^2", lambda t: t * t)]
VALUES = [f(T) for _, f in ELEMS]
assert VALUES == sorted(VALUES) and len(set(VALUES)) == len(VALUES)
POS = [-1.0, 0.0, 0.32, 1.0, 2.0, 4.6, 5.4, 6.4, 7.6]

ALT = ("One horizontal line. On its left part are the real numbers -1, 0, 1 and 2, with a point 1/t just to the "
       "right of 0. A dotted gap follows. On the right part, after the gap, are the points t, t + 1, 2t and t "
       "squared. A brace under the left part says real numbers; a brace under the right part says larger than "
       "every real number.")


@figure("f8-rcfm-infinite", size=(FULL * 0.9, 1.35), alt=ALT)
def infinite(c):
    c.segment((-1.7, 0), (2.9, 0), width=0.6)
    c.segment((2.9, 0), (3.9, 0), width=0.6, dash="dotted")
    c.arrow((3.9, 0), (8.3, 0), width=0.6)
    c.path([(-1.7, 0), (-2.0, 0)], width=0.6, arrow="->")
    for (name, _), x in zip(ELEMS, POS):
        hot = name == "1/t"
        c.point((x, 0), r=2.0, color="accent" if hot else "ink")
        c.label((x, 0), name, pos="above", size="footnotesize", gap=5, color="accent" if hot else "ink")
    c.brace((2.3, -0.25), (-1.5, -0.25), "real numbers", math=False, size="footnotesize")
    c.brace((8.0, -0.25), (4.3, -0.25), "larger than every real number", math=False, size="footnotesize")
