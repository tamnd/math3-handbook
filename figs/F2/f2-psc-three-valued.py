"""F2, Chapter 4, fig:psc-three-valued. Left: the table of a -> b on the three values 0, 1/2, 1, where a -> b is 1 when
a <= b and b otherwise. Right: the values of p or not p, not not p -> p and Peirce's law under w(p) = 1/2, w(q) = 0,
step by step.

The program computes the table, checks that its corners are the classical table, and evaluates the three formulas.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

H_ = F(1, 2)
VALS = [F(0), H_, F(1)]


def imp(a, b):
    return F(1) if a <= b else b


def neg(a):
    return imp(a, F(0))


for a in (0, 1):
    for b in (0, 1):
        assert imp(F(a), F(b)) == max(1 - a, b)

p, q = H_, F(0)
STEPS = [
    (r"p \vee \neg p", [(r"\neg p", neg(p))], max(p, neg(p))),
    (r"\neg \neg p \to p", [(r"\neg p", neg(p)), (r"\neg \neg p", neg(neg(p)))], imp(neg(neg(p)), p)),
    (r"((p \to q) \to p) \to p", [(r"p \to q", imp(p, q)), (r"(p \to q) \to p", imp(imp(p, q), p))],
     imp(imp(imp(p, q), p), p)),
]
assert all(v == H_ for _, _, v in STEPS)


def tv(x):
    return {F(0): "0", H_: r"\tfrac{1}{2}", F(1): "1"}[x]


ALT = ("Left: a three by three table of a implies b, with a in the rows and b in the columns, each running over 0, one "
       "half and 1. Row 0 is 1, 1, 1. Row one half is 0, 1, 1. Row 1 is 0, one half, 1. The four corners are marked as "
       "the classical table. Right: under w of p equal to one half and w of q equal to 0, three formulas with their "
       "steps. p or not p: not p is 0, so the value is one half. Not not p implies p: not p is 0, not not p is 1, so "
       "the value is one half. Peirce's law: p implies q is 0, (p implies q) implies p is 1, so the value is one half.")


@figure("f2-psc-three-valued", size=(FULL, 1.3), alt=ALT)
def three(c):
    W, H = (FULL - 0.12) * 2.54, (1.3 - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, top, dx, dy = 0.6, H - 0.35, 0.85, 0.72
    c.label((x0, top), r"a \to b", pos="center", size="small")
    for j, b in enumerate(VALS):
        c.label((x0 + (j + 1) * dx, top), tv(b), pos="center", size="small", color="muted")
    c.segment((x0 - 0.5, top - dy / 2), (x0 + 3.5 * dx, top - dy / 2), color="ink", width=0.4)
    c.segment((x0 + dx / 2, top + 0.3), (x0 + dx / 2, top - 3.5 * dy), color="ink", width=0.4)
    for i, a in enumerate(VALS):
        y = top - (i + 1) * dy
        c.label((x0, y), tv(a), pos="center", size="small", color="muted")
        for j, b in enumerate(VALS):
            x = x0 + (j + 1) * dx
            corner = i != 1 and j != 1
            if corner:
                c.rounded_rect(x - 0.3, y - 0.3, x + 0.3, y + 0.3, 0.08, color="accent", width=0.4)
            c.label((x, y), tv(imp(a, b)), pos="center", size="small", color="accent" if corner else "ink")
    xr = 5.0
    c.label((xr, top), r"w(p) = \tfrac{1}{2}, \ w(q) = 0", pos="right", size="small", gap=0)
    c.text((W - 0.35, top), "value", size="footnotesize", color="muted")
    for k, (f, steps, v) in enumerate(STEPS):
        y = top - (k + 1) * dy - 0.05
        c.label((xr, y), f, pos="right", size="small", gap=0)
        s = ", \\ ".join(f"{t} = {tv(x)}" for t, x in steps)
        c.label((xr + 2.9, y), s, pos="right", size="small", gap=0, color="muted")
        c.label((W - 0.35, y), tv(v), pos="center", size="small", color="accent")
