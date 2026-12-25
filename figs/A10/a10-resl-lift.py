"""A10, Chapter 3, fig:resl-lift. One step of the comparison theorem.

The composite P_n -> P_{n-1} -> Q_{n-1} is colored. It goes to 0 in Q_{n-2}, so it lifts to the dashed arrow phi_n. The
program checks such steps for the resolution of Z/2 over Z/4 and the lifts 1 and 3 of the identity.
"""

from mhb.figlib import FULL, figure

for phi in (1, 3):
    composite = phi * 2 % 4
    assert composite * 2 % 4 == 0
    lifts = [y for y in range(4) if 2 * y % 4 == composite]
    assert lifts == [1, 3] and phi in lifts

ALT = ("Two rows of three terms, P with the indices n, n minus 1 and n minus 2 above Q with the same indices, joined by "
       "horizontal arrows d. Vertical arrows phi go down in the second and the third column. The path from P n to P n "
       "minus 1 and down to Q n minus 1 is colored. A dashed vertical arrow phi n goes from P n to Q n.")

X = [0.0, 2.1, 4.2]
YP, YQ = 1.35, 0.0
G = 0.4


@figure("a10-resl-lift", size=(FULL, 2.0), alt=ALT)
def lift(c):
    for x, n in zip(X, ("n", "{n-1}", "{n-2}")):
        c.label((x, YP), f"P_{n}", pos="center")
        c.label((x, YQ), f"Q_{n}", pos="center")
    for y, side in ((YP, "above"), (YQ, "below")):
        c.arrow((X[0] - 1.1, y), (X[0] - G, y), color="muted", width=0.6)
        c.arrow((X[2] + G, y), (X[2] + 1.1, y), color="muted", width=0.6)
        for k in (0, 1):
            on = y == YP and k == 0
            c.arrow((X[k] + G, y), (X[k + 1] - G, y), color="accent" if on else "ink", width=1.0 if on else 0.6,
                    label="d", pos=side, at=0.5)
    c.arrow((X[0], YP - 0.23), (X[0], YQ + 0.23), color="accent", width=1.0, dash="dashed", label=r"\varphi_n",
            pos="left", at=0.5)
    c.arrow((X[1], YP - 0.23), (X[1], YQ + 0.23), color="accent", width=1.0, label=r"\varphi_{n-1}", pos="right", at=0.5)
    c.arrow((X[2], YP - 0.23), (X[2], YQ + 0.23), width=0.6, label=r"\varphi_{n-2}", pos="right", at=0.5)
