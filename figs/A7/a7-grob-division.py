"""A7, Chapter 13, fig:grob-division. The division of x^3 + 2xy + y by x^2 - y and xy - 1 in lex, term by term.

The program runs the division algorithm on dictionaries from exponents to coefficients and records, for each step,
what is left and the column that receives the new term. It checks the four steps drawn and the final identity.
"""

from mhb.figlib import WIDE, figure, tint

F = {(3, 0): 1, (1, 1): 2, (0, 1): 1}
DIV = [{(2, 0): 1, (0, 1): -1}, {(1, 1): 1, (0, 0): -1}]


def plus(p, q, c=1, t=(0, 0)):
    out = dict(p)
    for (a, b), v in q.items():
        k = (a + t[0], b + t[1])
        out[k] = out.get(k, 0) + c * v
        if out[k] == 0:
            del out[k]
    return out


p, got, steps = dict(F), [{}, {}, {}], []
while p:
    m = max(p)                      # tuples compare lexicographically
    col = next((i for i, g in enumerate(DIV) if all(a >= b for a, b in zip(m, max(g)))), 2)
    lead = max(DIV[col]) if col < 2 else (0, 0)
    t, c = (m[0] - lead[0], m[1] - lead[1]), p[m]
    steps.append((dict(p), col, t, c))
    got[col][t] = c
    p = plus(p, DIV[col], -c, t) if col < 2 else {k: v for k, v in p.items() if k != m}
assert [(s[1], s[2], s[3]) for s in steps] == [(0, (1, 0), 1), (1, (0, 0), 3), (2, (0, 1), 1), (2, (0, 0), 3)]
assert [s[0] for s in steps[1:]] == [{(1, 1): 3, (0, 1): 1}, {(0, 1): 1, (0, 0): 3}, {(0, 0): 3}]
total = dict(got[2])
for i in (0, 1):
    for t, c in got[i].items():
        total = plus(total, DIV[i], c, t)
assert total == F

ROWS = ["x^3 + 2xy + y", "3xy + y", "y + 3", "3", "0"]
TERMS = ["x", "3", "y", "3"]
HEADS = [("q_1", "x^2 - y"), ("q_2", "xy - 1"), ("r", "")]
ALT = ("A table with the column of what is left and three columns q1 for x^2 - y, q2 for xy - 1, and r. From x^3 + 2xy + y an "
       "arrow leads to x in the column q1. From 3xy + y an arrow leads to 3 in the column q2. From y + 3 an arrow leads to y "
       "in the column r, and from 3 an arrow leads to 3 in the column r. The last line is 0. The sums under the columns are x, 3 and y + 3.")
COL = "accent"
XS = [3.0, 4.3, 5.6]
H = 0.42


@figure("a7-grob-division", size=(WIDE * 0.9, 2.5), alt=ALT)
def division(c):
    c.text((0.6, 0.62), "what is left", size="footnotesize", color="muted")
    for x, (q, d) in zip(XS, HEADS):
        c.label((x, 0.75), q, pos="center")
        c.label((x, 0.45), d or r"\text{remainder}", pos="center", size="footnotesize", color="muted")
        c.segment((x - 0.45, 0.25), (x + 0.45, 0.25), color="muted", width=0.5)
        c.segment((x - 0.45, -4 * H + 0.14), (x + 0.45, -4 * H + 0.14), color="muted", width=0.5)
    for i, row in enumerate(ROWS):
        c.label((0.6, -i * H), row, pos="center")
    for i, (_, col, _, _) in enumerate(steps):
        y = -i * H
        c.arrow((1.45, y), (XS[col] - 0.2, y), color=tint(COL, 0.35), width=0.7)
        c.label((XS[col], y), TERMS[i], pos="center", color=COL)
    for x, s in zip(XS, ["x", "3", "y + 3"]):
        c.label((x, -4 * H - 0.08), s, pos="center", color=COL)
