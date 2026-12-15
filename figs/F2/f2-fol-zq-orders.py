"""F2, Chapter 5, fig:fol-zq-orders. The orders N, Z and Q, with the two sentences that tell them apart.

The program checks the two sentences on finite windows: 0 is the least element of N, each integer in a window has a
smaller integer, there is no integer strictly between 0 and 1, and the midpoint of two rationals lies between them.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

N = range(0, 10)
Z = range(-10, 10)
assert all(not (y < 0) for y in N)
assert all(any(y < x for y in range(-11, 10)) for x in Z)
assert not any(0 < z < 1 for z in Z)
Q = [Fraction(k, 6) for k in range(-12, 13)]
assert all(p < (p + q) / 2 < q for p in Q for q in Q if p < q)

ALT = ("Three number lines, one above the other. The top line is the natural numbers 0 to 5, starting at 0 and "
       "continuing to the right, with 0 marked as the least element. The middle line is the integers minus 2 to 3, "
       "continuing both ways, with the empty gap between 0 and 1 marked. The bottom line is the rational numbers, a "
       "full line with 0, one half and 1 marked. Between the top and middle lines: there exists x for all y not y "
       "less than x, true in N and false in Z. Between the middle and bottom lines: the density sentence delta, "
       "false in Z and true in Q.")

H_IN = 1.9


@figure("f2-fol-zq-orders", size=(FULL, H_IN), alt=ALT)
def orders(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, x1, step = 1.6, 8.0, 1.0
    zero = 3.6
    rows = {"N": H - 0.6, "Z": H / 2, "Q": 0.6}
    for name, y in rows.items():
        c.label((0.6, y), r"(\mathbb{" + name + r"}, <)", pos="center", size="small")
    # N
    y = rows["N"]
    c.segment((zero, y), (x1, y), color="muted", width=0.4)
    for k in range(5):
        c.point((zero + k * step, y), str(k), pos="below", size="scriptsize",
                color="accent" if k == 0 else "ink")
    c.label((x1 + 0.2, y), r"\dots", pos="center", size="scriptsize", color="muted")
    c.text((zero, y + 0.4), "least element", pos="center", size="scriptsize", color="accent")
    # Z
    y = rows["Z"]
    c.segment((x0, y), (x1, y), color="muted", width=0.4)
    for k in range(-2, 5):
        c.point((zero + k * step, y), str(k), pos="below", size="scriptsize")
    c.label((x0 - 0.2, y), r"\dots", pos="center", size="scriptsize", color="muted")
    c.label((x1 + 0.2, y), r"\dots", pos="center", size="scriptsize", color="muted")
    c.brace((zero + 0.12, y + 0.15), (zero + step - 0.12, y + 0.15), color="accent")
    c.text((zero + step / 2, y + 0.6), "no element", pos="center", size="scriptsize", color="accent")
    # Q
    y = rows["Q"]
    c.segment((x0, y), (x1, y), color="ink", width=0.9)
    for k, lab in [(0, "0"), (0.5, r"\tfrac{1}{2}"), (1, "1")]:
        c.tick((zero + k * step, y), length=4.0)
        c.label((zero + k * step, y - 0.12), lab, pos="below", size="scriptsize")
    # the sentences
    xs = 9.3
    c.label((xs, (rows["N"] + rows["Z"]) / 2 + 0.2), r"\exists x \, \forall y \, \neg (y < x)", pos="right",
            size="footnotesize", gap=0)
    c.label((xs, (rows["N"] + rows["Z"]) / 2 - 0.25), r"\text{true in } \mathbb{N} \text{, false in } \mathbb{Z}", pos="right", size="scriptsize",
           color="muted", gap=0)
    c.label((xs, (rows["Z"] + rows["Q"]) / 2 + 0.2), r"\delta", pos="right", size="footnotesize", gap=0)
    c.label((xs, (rows["Z"] + rows["Q"]) / 2 - 0.25), r"\text{false in } \mathbb{Z} \text{, true in } \mathbb{Q}", pos="right", size="scriptsize",
           color="muted", gap=0)
