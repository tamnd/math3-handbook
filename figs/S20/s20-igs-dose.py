"""S20, Chapter 11, fig:igs-dose (04-igs-bounce.md).

The mass of a medicine in the body over ten days: 80 mg each morning, and the body removes half of what is in it in
one day, drawn as the smooth decay m * 0.5^t during each day. The asserts check that the amounts right after the
doses are 80 (1 + 1/2 + ... + 1/2^(n-1)) = 160 - 160/2^n, that they stay below 160, and that the amounts right
before the doses are half of them.
"""
from fractions import Fraction as Q

from mhb.figlib import FULL, figure

DAYS = 10
after = [Q(80)]
for _ in range(DAYS - 1):
    after.append(after[-1] / 2 + 80)
assert after[:3] == [80, 120, 140]
assert all(after[n - 1] == 80 * sum(Q(1, 2 ** k) for k in range(n)) == 160 - Q(160, 2 ** n)
           for n in range(1, DAYS + 1))
assert all(a < 160 for a in after)
before = [a / 2 for a in after]


@figure("s20-igs-dose", size=(FULL * 0.9, 1.9), aspect="auto", alt="A saw-tooth graph of mass in milligrams against days from 0 to 10. Each morning the mass jumps up by 80, and during the day it falls to half. The tops 80, 120, 140 and so on approach a dashed line at 160, and the bottoms approach a dashed line at 80.")
def dose(c):
    c.axes(0, DAYS, 0, 175, xlabel="\\text{day}", ylabel="\\text{mg}", xticks=[2, 4, 6, 8, 10],
           yticks=[40, 80, 120, 160])
    pts = [(0.0, 0.0)]
    for n, a in enumerate(after):
        pts.append((float(n), float(a)))
        pts += [(n + k / 20, float(a) * 0.5 ** (k / 20)) for k in range(1, 21)]
    c.path(pts, color="accent", width=1.0)
    for y in (160, 80):
        c.path([(0, y), (DAYS, y)], color="muted", dash="dashed", width=0.8)
    for n in range(1, 3):
        c.label((n, float(after[n])), str(after[n]), pos="above left", size="footnotesize")
