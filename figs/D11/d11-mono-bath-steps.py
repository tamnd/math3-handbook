"""D11, Chapter 3, fig:mono-bath-steps. The number of steps L(C) for each of the 16 starts with n = 4 coins.

The method: the program runs the process of IMO 2019, Problem 5, from each configuration, checks that the values of
L add up to 80, so that the average is 5 = n(n + 1)/4, that the largest is 10 = n(n + 1)/2 at TTHH, and checks the
recursion of the section: for a configuration that ends in H, L(C'H) = L(C'*) + n, where C'* is C' reversed with
every coin turned over.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

N = 4
FLIP = {"H": "T", "T": "H"}


def L(c):
    c, n = list(c), 0
    while "H" in c:
        k = c.count("H")
        c[k - 1] = FLIP[c[k - 1]]
        n += 1
    return n


STATES = ["".join(p) for p in product("TH", repeat=N)]
LS = [L(s) for s in STATES]
assert sum(LS) == 80 and max(LS) == 10 and STATES[LS.index(10)] == "TTHH" and LS.count(10) == 1
for s in STATES:
    if s.endswith("H"):
        star = "".join(FLIP[x] for x in reversed(s[:-1]))
        assert L(s) == L(star) + N

ALT = ("A bar chart with one bar for each of the 16 strings of four letters H and T, from TTTT to HHHH. The "
       "letters of each string are written one above the other under its bar. The bar heights are the values "
       "of L, from 0 for TTTT to 10 for TTHH. The bars of the strings that end in H are darker. A dashed "
       "line at height 5 marks the average.")

W, U = 0.3, 0.16


@figure("d11-mono-bath-steps", size=(FULL, 2.3), aspect="auto", alt=ALT)
def steps(c):
    for k, (s, l) in enumerate(zip(STATES, LS)):
        x = k * W
        c.polygon([(x, 0), (x + 0.8 * W, 0), (x + 0.8 * W, l * U), (x, l * U)], color="accent", width=0.3,
                  fill=tint("accent", 0.55 if s.endswith("H") else 0.85))
        c.label((x + 0.4 * W, l * U), str(l), pos="above", size="scriptsize", gap=1)
        for j, ch in enumerate(s):
            c.label((x + 0.4 * W, -0.12 - j * 0.15), rf"\mathrm{{{ch}}}", pos="center", size="tiny")
    c.segment((0, 0), (len(STATES) * W, 0), color="ink", width=0.5)
    c.segment((0, 5 * U), (len(STATES) * W, 5 * U), color="ink", width=0.5, dash="dashed")
    c.text((len(STATES) * W + 0.05, 5 * U), "average 5", pos="right", size="footnotesize")
