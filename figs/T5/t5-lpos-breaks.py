"""T5, Chapter 10, fig:lpos-breaks. The possible breaks of totally ramified cyclic extensions of degree p over Q_p and
over F_p((t)).

Over F_p((t)) the breaks are the whole numbers m > 0 that p does not divide. Over Q_p a totally ramified cyclic
extension of degree p has the exponent d = (p - 1)(m + 1), and d is at most p - 1 + p. For p = 2 the fields
Q_2(sqrt 3) and Q_2(sqrt 2) have d = 2 and d = 3. For odd p a break m must be 1, because m = 1 is the only m >= 1 with
(p - 1)(m + 1) <= 2p - 1, and the field in Q_p(zeta_{p^2}) has it.
"""

from mhb.figlib import FULL, figure

LAST = 12
NUMBER = {p: [m for m in range(1, 9) if (p - 1) * (m + 1) <= 2 * p - 1] for p in (2, 3, 5)}
SERIES = {p: [m for m in range(1, LAST + 1) if m % p] for p in (2, 3, 5)}
assert NUMBER == {2: [1, 2], 3: [1], 5: [1]}
assert SERIES[2] == [1, 3, 5, 7, 9, 11] and 10 not in SERIES[5]

ALT = ("Three pairs of rows over the numbers 1 to 12. For Q_2 there are squares at 1 and 2, for Q_3 and Q_5 only at 1. "
       "For F_2((t)) there are open circles at the odd numbers, for F_3((t)) at the numbers that are not multiples of 3, "
       "and for F_5((t)) at those that are not multiples of 5. The circles go on to the right.")


@figure("t5-lpos-breaks", size=(FULL, 2.8), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.7, 13.4, -1.0, 7.6)
    for m in range(1, LAST + 1):
        ends = [0.0]
        for y, p in ((1.7, 5), (4.3, 3), (6.9, 2)):  # the grid line stops at the filled squares
            if m in NUMBER[p]:
                ends += [y - 0.21, y + 0.21]
        ends.append(7.4)
        for lo, hi in zip(ends[::2], ends[1::2]):
            c.segment((m, lo), (m, hi), color="light", width=0.5)
        c.label((m, -0.55), str(m), pos="center", size="scriptsize", color="muted", gap=0)
    for k, p in enumerate((2, 3, 5)):
        y = 6.9 - 2.6 * k
        c.label((0.2, y), rf"\mathbb{{Q}}_{p}", pos="left", size="footnotesize", gap=0)
        c.label((0.2, y - 1.0), rf"\mathbb{{F}}_{p}((t))", pos="left", size="footnotesize", gap=0)
        for m in NUMBER[p]:
            c.region([(m - 0.13, y - 0.21), (m + 0.13, y - 0.21), (m + 0.13, y + 0.21), (m - 0.13, y + 0.21)],
                     color="ink", k=0.0, edge="ink", width=0.8)
        for m in SERIES[p]:
            c.point((m, y - 1.0), color="accent", hollow=True, r=2.0)
        c.label((12.85, y - 1.0), r"\cdots", pos="center", size="footnotesize", color="accent", gap=0)
