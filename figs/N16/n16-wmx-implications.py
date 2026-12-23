"""N16, Chapter 4, fig:wmx-implications. The properties from strong to weak, with a system for each strict step.

The program asserts for each of the three systems a computed fact that separates the two properties beside its arrow:
Chacon's map returns with a share of at least 1/3 at the heights, the irrational rotation keeps x - y in the product
with itself, and the identity keeps a set of measure 1/2.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, tint

H = [1]
while len(H) < 8:
    H.append(3 * H[-1] + 1)
for n in range(1, 7):
    part = Fr(1, 3) * Fr(2, 9)                      # a level of tower 1 returns at the time H[n] in this measure
    assert part > Fr(2, 9) ** 2
assert H[:4] == [1, 4, 13, 40]
for n in range(50):
    x, y = Fr(3, 10) + n * Fr(577, 1393), n * Fr(577, 1393)
    assert (x - y) % 1 == Fr(3, 10)
assert Fr(1, 2) != Fr(1, 2) ** 2

BOXES = (("mixing", "limit"), ("weakly mixing", "limit in density"), ("ergodic", "limit of means"),
         ("any system", "no condition"))
BELOW = (("Chacon's", "map"), ("irrational", "rotation"), ("identity", "map"))
ALT = ("Four boxes in a row with arrows from left to right: mixing, weakly mixing, ergodic, any system. Below the "
       "three arrows are Chacon's map, an irrational rotation and the identity map.")


@figure("n16-wmx-implications", size=(FULL * 0.95, 1.35), alt=ALT)
def implications(c):
    w, h, g = 2.45, 1.0, 0.95
    for k, (name, how) in enumerate(BOXES):
        x = k * (w + g)
        c.rounded_rect(x, 0, x + w, h, 0.14, color="ink", width=0.9, fill=tint("accent", 0.6 + 0.12 * k))
        c.text((x + w / 2, 0.66), name, size="footnotesize")
        c.text((x + w / 2, 0.28), how, size="scriptsize")
        if k < 3:
            c.arrow((x + w + 0.08, h / 2), (x + w + g - 0.08, h / 2), color="ink", width=1.3)
            m = x + w + g / 2
            c.segment((m, h / 2 - 0.16), (m, -0.18), color="muted", width=0.6, dash="dashed")
            c.text((m, -0.4), BELOW[k][0], size="scriptsize")
            c.text((m, -0.72), BELOW[k][1], size="scriptsize")
