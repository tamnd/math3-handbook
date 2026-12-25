from _anpt import primes
from mhb.figlib import FULL, figure

PS = [2, 3, 5, 7]
nodes, edges, leaves = [], [], []


def build(v, a, sign, x0, x1):
    """The node phi(v, a) over the interval [x0, x1], and all nodes under it. Returns its place and its value."""
    x = (x0 + x1) / 2
    nodes.append((x, a, v))
    if a == 0:
        leaves.append(sign * v)
        return x, v
    p = PS[a - 1]
    xl, vl = build(v, a - 1, sign, x0, x)
    xr, vr = build(v // p, a - 1, -sign, x, x1)
    edges.extend([((x, a), (xl, a - 1), False), ((x, a), (xr, a - 1), True)])
    return x, vl - vr


root, value = build(100, 4, 1, 0, 16)
assert len(leaves) == 16 and sum(leaves) == value == 22
assert value == sum(1 for n in range(1, 101) if all(n % p for p in PS))
assert value + 4 - 1 == len(primes(100)) == 25
ALT = ("A tree with the number 100 at the top. Each node has two branches down: a solid one keeps the number, and a "
       "dashed one divides it by 7 on the first level, by 5 on the second, by 3 on the third and by 2 on the fourth, "
       "without the remainder. The sixteen numbers at the bottom are 100, 50, 33, 16, 20, 10, 6, 3, 14, 7, 4, 2, 2, 1, 0 "
       "and 0, and with their signs the sum is 22.")
assert [abs(v) for v in leaves] == [100, 50, 33, 16, 20, 10, 6, 3, 14, 7, 4, 2, 2, 1, 0, 0]


@figure("t3-anpt-legendre", size=(FULL, 2.6), aspect="auto", alt=ALT)
def tree(c):
    for p, q, minus in edges:
        c.segment(p, q, color="ink" if minus else "accent", dash="dashed" if minus else "solid", width=0.8)
    for x, a, v in nodes:
        c.label((x, a), str(v), pos="center", size="footnotesize", halo=True)
    k = 0
    for x, a, v in nodes:
        if a == 0:
            c.label((x, a), "+" if leaves[k] > 0 or v == 0 and SIGN[k] > 0 else "-", pos="below", size="footnotesize", gap=7)
            k += 1
    for a, p in zip((3.5, 2.5, 1.5, 0.5), (7, 5, 3, 2)):
        c.label((-0.6, a), f"p = {p}", pos="center", size="footnotesize")


# The sign of a leaf is (-1)^(number of dashed branches on its path).
SIGN = [(-1) ** bin(k).count("1") for k in range(16)]
assert all(s * abs(v) == v for s, v in zip(SIGN, leaves))
