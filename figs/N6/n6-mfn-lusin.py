"""N6, Chapter 4, fig:mfn-lusin. A step function is continuous on a closed set of almost full measure.

f = (1/2) 1_[1/3, 2/3) + 1_[2/3, 1] on [0, 1], with jumps at 1/3 and 2/3. Remove the open intervals of length 0.06
around the jumps, (1/3 - 0.03, 1/3 + 0.03) and (2/3 - 0.03, 2/3 + 0.03), shaded. On the closed set F that remains,
f is constant on each of three closed pieces, so it is continuous on F; it is drawn thick there. The dashed function
g is f on F and linear on the two gaps, so g is continuous on [0, 1] and g = f on F.

The program checks that g = f on F, that g is continuous (its jumps on a fine grid are small), and that the
removed set has measure 0.12.
"""

from mhb.figlib import FULL, figure

H = 0.03
GAPS = [(1 / 3 - H, 1 / 3 + H), (2 / 3 - H, 2 / 3 + H)]


def f(x):
    return 0.0 if x < 1 / 3 else (0.5 if x < 2 / 3 else 1.0)


def g(x):
    for a, b in GAPS:
        if a < x < b:
            return f(a) + (f(b) - f(a)) * (x - a) / (b - a)
    return f(x)


XS = [i / 30000 for i in range(30001)]
assert all(g(x) == f(x) for x in XS if not any(a < x < b for a, b in GAPS))
assert max(abs(g(x) - g(y)) for x, y in zip(XS, XS[1:])) < 0.01
assert abs(sum(b - a for a, b in GAPS) - 0.12) < 1e-12

PIECES = [(0, GAPS[0][0], 0.0), (GAPS[0][1], GAPS[1][0], 0.5), (GAPS[1][1], 1, 1.0)]

ALT = ("A step function on the unit interval with three levels, 0, 1/2 and 1, and jumps at 1/3 and 2/3. Two narrow "
       "shaded bands cover the jumps. Outside the bands the three levels are drawn thick. A dashed line follows the "
       "levels and crosses each band on a slant, joining the levels without a jump.")


@figure("n6-mfn-lusin", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def lusin(p):
    for a, b in GAPS:
        p.region([(a, 0), (b, 0), (b, 1.15), (a, 1.15)], color="muted", k=0.8)
    p.axes(0, 1.05, 0, 1.15, xlabel="x", ylabel="", xticks=[1 / 3, 2 / 3, 1],
           xticklabels=[r"\tfrac13", r"\tfrac23", "1"], yticks=[0.5, 1], yticklabels=[r"\tfrac12", "1"], over=0.1)
    for a, b, v in PIECES:
        p.segment((a, v), (b, v), color="accent", width=2.2)
    p.path([(x, g(x)) for x in (0, GAPS[0][0], GAPS[0][1], GAPS[1][0], GAPS[1][1], 1)], color="ink", width=0.7,
           dash="dashed")
    p.label((0.83, 0.97), "g", pos="below", size="footnotesize")
    p.label((0.5, 0.5), "f", pos="above", size="footnotesize")
