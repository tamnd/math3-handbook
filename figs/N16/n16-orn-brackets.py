"""N16, Chapter 9, fig:orn-brackets. The first 20 digits of pi - 3 in base 4 as brackets with their partners.

The digits 0 and 1 are open brackets, 2 and 3 close brackets, and the bit is the digit mod 2. The digits come from the
formula of Machin with whole numbers. The program asserts the seven pairs, and that a stack and the walk of the types
give the same pairs.
"""

import math

from mhb.figlib import FULL, figure

BITS = 200


def arctan(d):
    """The arctangent of 1/d times 2^BITS."""
    term, s, k = (1 << BITS) // d, 0, 0
    while term:
        s += (-1) ** k * (term // (2 * k + 1))
        term //= d * d
        k += 1
    return s


R = 16 * arctan(5) - 4 * arctan(239) - (3 << BITS)
D = []
for _ in range(20):
    R *= 4
    D.append(R >> BITS)
    R &= (1 << BITS) - 1
T = [1 if a < 2 else -1 for a in D]
STACK, PAIRS = [], []
for j, t in enumerate(T, 1):
    if t == 1:
        STACK.append(j)
    elif STACK:
        PAIRS.append((STACK.pop(), j))
S = [0]
for t in T:
    S.append(S[-1] + t)
WALK = []
for i in range(1, 21):
    if T[i - 1] == 1:
        ends = [j for j in range(i + 1, 21) if S[j] == S[i - 1]]
        if ends:
            WALK.append((i, ends[0]))
assert sorted(PAIRS) == WALK == [(1, 2), (3, 8), (4, 7), (5, 6), (9, 10), (14, 15), (16, 17)]
assert STACK == [18, 19, 20]

ALT = ("Twenty brackets on a line, each with a bit below it. Seven arcs join open brackets to their partners, three of "
       "them inside each other. Three close brackets in the middle and three open brackets at the end have no arc.")


@figure("n16-orn-brackets", size=(FULL * 0.95, 1.5), aspect="auto", alt=ALT)
def brackets(c):
    free = [k for k in range(1, 21) if all(k not in p for p in PAIRS)]
    assert free == [11, 12, 13, 18, 19, 20]
    for i, j in PAIRS:
        m, r = (i + j) / 2, (j - i) / 2
        h = 0.55 + 0.42 * r
        c.polyline([(m - r * math.cos(math.pi * k / 48), 0.55 + h * math.sin(math.pi * k / 48)) for k in range(49)],
                   color="accent", width=1.1)
    for k, a in enumerate(D, 1):
        color = "muted" if k in free else "ink"
        c.label((k, 0.2), "(" if a < 2 else ")", pos="center", color=color, size="large")
        c.label((k, -0.5), str(a % 2), pos="center", color=color)
        c.label((k, -1.15), str(k), pos="center", color="muted", size="scriptsize")
    c.view(0.3, 20.7, -1.5, 2.8)
