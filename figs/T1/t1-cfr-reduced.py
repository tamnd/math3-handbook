"""T1, Chapter 7, fig:cfr-reduced. Reduced quadratic irrationals: x > 1 and -1 < x' < 0.

Each quadratic irrational x is drawn at the point (x, x'), where x' is its conjugate. Galois's theorem says that the
expansion of x is purely periodic exactly when the point lies in the strip x > 1, -1 < x' < 0. The program expands
each number below with exact integer arithmetic and checks the theorem for them.
"""

import math

from mhb.figlib import FULL, figure


def expand(P, Q, d, n):
    """The first n partial quotients of (P + sqrt d)/Q, with Q | d - P^2, by the integer recurrence."""
    r, out = math.isqrt(d), []
    for _ in range(n):
        a = (P + r) // Q if Q > 0 else (-P - r - 1) // -Q
        out.append(a)
        P = a * Q - P
        Q = (d - P * P) // Q
    return out


def purely_periodic(P, Q, d):
    seq = expand(P, Q, d, 60)
    return any(seq[:k] * (60 // k) == seq[:k * (60 // k)] for k in range(1, 30))


# (P, Q, d) for x = (P + sqrt d)/Q, with a name
NUMS = [(1, 2, 5, r"\varphi"), (1, 1, 2, r"1 + \sqrt 2"), (1, 1, 3, r"1 + \sqrt 3"), (2, 1, 7, r"2 + \sqrt 7"),
        (0, 1, 2, r"\sqrt 2"), (0, 1, 7, r"\sqrt 7"), (3, 1, 13, r"3 + \sqrt{13}"), (3, 2, 13, ""),
        (2, 1, 3, r"2 + \sqrt 3"), (0, 4, 52, r"\tfrac{\sqrt{13}}{2}")]
PTS = []
for P, Q, d, name in NUMS:
    assert (d - P * P) % Q == 0
    x, xc = (P + math.sqrt(d)) / Q, (P - math.sqrt(d)) / Q
    red = x > 1 and -1 < xc < 0
    assert red == purely_periodic(P, Q, d), (P, Q, d)
    PTS.append((x, xc, red, name))

POS = {r"\varphi": "above", r"1 + \sqrt 2": "above", r"1 + \sqrt 3": "below", r"2 + \sqrt 7": "above",
       r"3 + \sqrt{13}": "above", r"2 + \sqrt 3": "above", r"\sqrt 2": "right", r"\tfrac{\sqrt{13}}{2}": "right",
       r"\sqrt 7": "right"}

ALT = ("The plane with x across and its conjugate x' up. The shaded strip x > 1, -1 < x' < 0 holds the "
       "purely periodic numbers: phi, 1 + sqrt 2, 1 + sqrt 3, 2 + sqrt 7, 3 + sqrt 13 and (3 + sqrt 13)/2 as blue "
       "dots. Outside it lie sqrt 2, sqrt 7, 2 + sqrt 3 and sqrt 13 over 2 as grey dots.")


@figure("t1-cfr-reduced", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plane(c):
    c.view(-0.4, 7.2, -3.0, 1.0)
    c.region([(1, 0), (7, 0), (7, -1), (1, -1)], color="series1", k=0.85)
    c.axes(-0.2, 6.8, -2.8, 0.7, xlabel="x", ylabel="x'", xticks=[1, 2, 3, 4, 5, 6], yticks=[-2, -1], over=0.25)
    c.segment((1, -2.8), (1, 0.7), color="muted", width=0.4, dash="dashed")
    for x, xc, red, name in PTS:
        lab = name or r"\tfrac{3 + \sqrt{13}}{2}"
        c.point((x, xc), color="series1" if red else "muted", r=1.6, label=lab,
                pos=POS.get(name, "below"), size="scriptsize")
