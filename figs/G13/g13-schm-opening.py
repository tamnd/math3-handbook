"""G13, Chapter 3, fig:schm-opening. The projective lines over F_2, F_3, F_5 and F_7, and the paths of four numbers.

The program reduces the numbers modulo each prime and finds the places where two paths meet: the paths of (a : b) and
(c : d) meet over p exactly when p divides ad - bc.
"""

import math

from mhb.figlib import FULL, figure, tint

PRIMES = (2, 3, 5, 7)
NUMBERS = {"0": (1, 0), "2": (1, 2), "3/5": (5, 3), "inf": (0, 1)}      # the number b/a as the vector (a, b)


def place(v, p):
    """The point of the projective line over F_p: a remainder, or p for infinity."""
    a, b = v[0] % p, v[1] % p
    return p if a == 0 else b * pow(a, -1, p) % p


PATHS = {n: [place(v, p) for p in PRIMES] for n, v in NUMBERS.items()}
assert PATHS["3/5"] == [1, 0, 5, 2] and PATHS["2"] == [0, 2, 2, 2] and PATHS["inf"] == [2, 3, 5, 7]
MEET = set()
for m in NUMBERS:
    for n in NUMBERS:
        if m < n:
            (a, b), (c, d) = NUMBERS[m], NUMBERS[n]
            for i, p in enumerate(PRIMES):
                assert (PATHS[m][i] == PATHS[n][i]) == ((a * d - b * c) % p == 0)
                if PATHS[m][i] == PATHS[n][i]:
                    MEET.add((p, PATHS[m][i]))
assert MEET == {(2, 0), (3, 0), (5, 5), (7, 2)}

DX, TOP, R = 4.2, 7.0, 0.4
END = {"0": 0.0, "2": 2.0, "3/5": 4.4, "inf": TOP}
NAME = {"0": "0", "2": "2", "3/5": "3/5", "inf": r"\infty"}
STYLE = {"0": ("ink", "solid"), "2": ("ink", "dashed"), "3/5": ("accent", "solid"), "inf": ("muted", "solid")}

ALT = ("Four columns of dots for the primes 2, 3, 5 and 7. The column of p has the dots 0 to p - 1 and the dot infinity at the "
       "top. The path of 0 is a straight line at the bottom. The path of infinity is a straight line at the top. The path of 2 "
       "starts at 0 over 2 and then passes 2 three times. The path of 3/5 passes 1 over 2, 0 over 3, infinity over 5 and 2 "
       "over 7. The dots where two paths meet are shaded.")


def height(i, h):
    return TOP if h == PRIMES[i] else float(h)


def ease(p, q, n=30):
    return [(p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * (1 - math.cos(math.pi * s)) / 2)
            for s in (i / n for i in range(n + 1))]


@figure("g13-schm-opening", size=(FULL, 2.5), alt=ALT)
def opening(c):
    for n, hs in PATHS.items():
        stops = [(DX * i, height(i, h)) for i, h in enumerate(hs)] + [(DX * 3 + 2.6, END[n])]
        col, dash = STYLE[n]
        for p, q in zip(stops, stops[1:]):
            c.curve(ease(p, q), color=col, dash=dash, width=1.3 if n == "3/5" else 0.9)
        c.label(stops[-1], NAME[n], pos="right", color=col, gap=4)
    for i, p in enumerate(PRIMES):
        for h in range(p + 1):
            y = height(i, h)
            c.circle((DX * i, y), R, color="ink", width=0.6, fill=tint("accent", 0.65) if (p, h) in MEET else "white")
            c.label((DX * i, y), r"\infty" if h == p else str(h), pos="center", size="scriptsize")
        c.label((DX * i, -R), rf"\mathbb{{P}}^1(\mathbb{{F}}_{p})", pos="below", size="footnotesize", gap=5)
