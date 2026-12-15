"""T1, Chapter 1, fig:zn-hensel-tree. The roots of x^2 = 2 modulo 7, 49, 343 and 2401.

Each column is a modulus 7^k. Each box holds a root of x^2 = 2 modulo 7^k, with its digits in base 7 below it. An
arrow joins a root modulo 7^k to the root modulo 7^(k+1) above it: the two roots agree modulo 7^k, so the new root
keeps the old digits and adds one digit on the left. Each root has exactly one root above it, since the derivative
2x is not 0 modulo 7 at the roots 3 and 4. The program finds all roots by search and checks that there are two at
each level and that each reduces to a root of the level before.
"""

from mhb.figlib import FULL, figure

P, K = 7, 4


def digits(x, k):
    d = []
    for _ in range(k):
        d.append(x % P)
        x //= P
    return "".join(str(t) for t in reversed(d))


ROOTS = {k: [x for x in range(P ** k) if (x * x - 2) % P ** k == 0] for k in range(1, K + 1)}
assert ROOTS[1] == [3, 4] and all(len(r) == 2 for r in ROOTS.values())
CHAINS = [[3], [4]]
for k in range(2, K + 1):
    for ch in CHAINS:
        up = [x for x in ROOTS[k] if x % P ** (k - 1) == ch[-1]]
        assert len(up) == 1
        ch.append(up[0])
assert CHAINS == [[3, 10, 108, 2166], [4, 39, 235, 235]]

ALT = ("Four columns headed modulo 7, modulo 49, modulo 343 and modulo 2401. The top row holds the roots 3, 10, 108 "
       "and 2166 with the base 7 digits 3, 13, 213 and 6213; the bottom row holds 4, 39, 235 and 235 with the digits "
       "4, 54, 454 and 0454. Arrows join each root to the next one in its row.")


@figure("t1-zn-hensel-tree", size=(FULL, 1.7), alt=ALT)
def tree(c):
    dx, w, h = 3.2, 1.5, 0.55
    for k in range(1, K + 1):
        x = (k - 1) * dx
        c.text((x, 2.15), rf"modulo $7^{k} = {P ** k}$", pos="center", size="footnotesize")
    for row, ch in enumerate(CHAINS):
        y = 1.2 - 1.35 * row
        col = "series1" if row == 0 else "series2"
        for k, v in enumerate(ch, start=1):
            x = (k - 1) * dx
            c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color=col, width=0.7)
            c.label((x, y + 0.08), str(v), pos="center", size="footnotesize")
            c.label((x, y - 0.17), rf"({digits(v, k)})_7", pos="center", size="scriptsize", color="muted")
            if k < K:
                c.arrow((x + w / 2 + 0.05, y), (x + dx - w / 2 - 0.05, y), color=col, width=0.8)
