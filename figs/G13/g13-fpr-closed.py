"""G13, Chapter 4, fig:fpr-closed. A chain of closed subschemes of the line and of their ideals.

An ideal is a pair (m, n) of exponents and stands for (x^m (x - 1)^n). The program checks that the ideals become larger.
"""

from mhb.figlib import FULL, figure, tint

ROWS = [("(0)", None), ("(x^3(x - 1))", (3, 1)), ("(x^2(x - 1))", (2, 1)), ("(x(x - 1))", (1, 1)), ("(x)", (1, 0)), ("(1)", (0, 0))]
E = [e for _, e in ROWS[1:]]
assert all(p != q and p[0] >= q[0] and p[1] >= q[1] for p, q in zip(E, E[1:]))
L, STEP, X = 3.0, 0.78, (-1.1, 1.1)
RADIUS = {2: 0.2, 3: 0.32}

ALT = ("Six rows, each with an ideal of k[x] at the left, a line in the middle and the dimension of the quotient ring at the right. "
       "For (0) the whole line is marked. For x^3(x - 1) there is a point with a large disc and a simple point, for x^2(x - 1) "
       "the disc is smaller, and for x(x - 1) there are two simple points. For (x) one point remains, and for (1) no point "
       "remains. The dimensions are infinity, 4, 3, 2, 1 and 0.")


@figure("g13-fpr-closed", size=(FULL, 2.6), alt=ALT)
def closed(c):
    c.label((-L - 1.6, 0.72), "I", pos="center")
    c.label((0, 0.72), r"\operatorname{Spec} k[x]/I", pos="center")
    c.label((L + 1.6, 0.72), r"\dim_k k[x]/I", pos="center")
    for i, (name, e) in enumerate(ROWS):
        y = -STEP * i
        c.label((-L - 1.6, y), name, pos="center")
        c.label((L + 1.6, y), r"\infty" if e is None else str(sum(e)), pos="center")
        if e is None:
            c.segment((-L, y), (L, y), color="accent", width=1.6)
            continue
        c.segment((-L, y), (L, y), color="light", width=0.6)
        for x, m in zip(X, e):
            if m > 1:
                c.circle((x, y), RADIUS[m], color="accent", width=0.6, fill=tint("accent", 0.75))
            if m:
                c.point((x, y), color="ink", r=2.0)
