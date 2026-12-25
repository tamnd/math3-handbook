"""A7, Chapter 13, fig:grob-opening. Two divisions of x^2 y + x y^2 + y^2 by xy - 1 and y^2 - 1.

A polynomial is a dictionary from exponents to coefficients. The program runs both divisions in the graded
lexicographic order, records what is left after each step, and checks it against the lines of the figure.
"""

from mhb.figlib import WIDE, figure, tint

F = {(2, 1): 1, (1, 2): 1, (0, 2): 1}
XY, YY = {(1, 1): 1, (0, 0): -1}, {(0, 2): 1, (0, 0): -1}


def key(m):
    return (sum(m), m)


def run(p, divisors):
    p, states = dict(p), [dict(p)]
    while True:
        for m in [max(p, key=key)]:
            hit = [g for g in divisors if all(a >= b for a, b in zip(m, max(g, key=key)))]
        if not hit:
            return states
        lead = max(hit[0], key=key)
        c, t = p[m], (m[0] - lead[0], m[1] - lead[1])
        for e, a in hit[0].items():
            k = (e[0] + t[0], e[1] + t[1])
            p[k] = p.get(k, 0) - c * a
            if p[k] == 0:
                del p[k]
        states.append(dict(p))


X, Y, ONE, Y2, XY2 = (1, 0), (0, 1), (0, 0), (0, 2), (1, 2)
LEFT = run(F, [XY, YY])
RIGHT = run(F, [YY, XY])
assert LEFT == [F, {XY2: 1, Y2: 1, X: 1}, {Y2: 1, X: 1, Y: 1}, {X: 1, Y: 1, ONE: 1}]
assert RIGHT == [F, {XY2: 1, Y2: 1, X: 1}, {Y2: 1, X: 2}, {X: 2, ONE: 1}]

COLUMNS = [
    (0.0, r"xy - 1 \text{ first}", ["x^2y + xy^2 + y^2", "xy^2 + y^2 + x", "y^2 + x + y", "x + y + 1"],
     ["x(xy - 1)", "y(xy - 1)", "1(y^2 - 1)"]),
    (3.6, r"y^2 - 1 \text{ first}", ["x^2y + xy^2 + y^2", "xy^2 + y^2 + x", "y^2 + 2x", "2x + 1"],
     ["x(xy - 1)", "x(y^2 - 1)", "1(y^2 - 1)"]),
]
ALT = ("Two columns of polynomials joined by arrows. Left, with xy - 1 first: x^2y + xy^2 + y^2, then minus x(xy - 1) gives "
       "xy^2 + y^2 + x, minus y(xy - 1) gives y^2 + x + y, minus 1(y^2 - 1) gives x + y + 1 in a box. Right, with y^2 - 1 "
       "first: the same first step, then minus x(y^2 - 1) gives y^2 + 2x, minus 1(y^2 - 1) gives 2x + 1 in a box.")
COL = "accent"
STEP = 0.72


@figure("a7-grob-opening", size=(WIDE * 0.95, 2.6), alt=ALT)
def opening(c):
    for x, head, lines, steps in COLUMNS:
        c.label((x, 0.55), head, pos="center", size="footnotesize", color="muted")
        for i, line in enumerate(lines):
            y = -i * STEP
            last = i == len(lines) - 1
            if last:
                c.rounded_rect(x - 0.65, y - 0.18, x + 0.65, y + 0.18, 0.08, color=COL, width=0.8)
            c.label((x, y), line, pos="center", color=COL if last else "ink")
        for i, step in enumerate(steps):
            y = -i * STEP
            c.arrow((x, y - 0.2), (x, y - STEP + 0.2), color=tint(COL, 0.35), width=0.7)
            c.label((x + 0.08, y - STEP / 2), "- " + step, pos="right", size="footnotesize", color="muted")
