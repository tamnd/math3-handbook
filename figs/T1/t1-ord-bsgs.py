"""T1, Chapter 2, fig:ord-bsgs. Baby steps and giant steps for 2^x = 3 (mod 101).

With m = 10, the baby steps are the powers 2^j for j = 0, ..., 9, stored in a table. The giant steps start at
h = 3 and multiply by 2^(-10) = 65 each time: 3, 94, 50, 18, 59, 98, 7. The seventh value 7 = 2^9 is in the table,
at i = 6 and j = 9, so x = 6 * 10 + 9 = 69. The program computes both lists and checks the match.
"""

from mhb.figlib import FULL, figure, tint

P, G, H, M = 101, 2, 3, 10
BABY = [pow(G, j, P) for j in range(M)]
STEP = pow(pow(G, M, P), -1, P)
GIANT = []
y = H
for i in range(M):
    GIANT.append(y)
    if y in BABY:
        break
    y = y * STEP % P
I, J = len(GIANT) - 1, BABY.index(GIANT[-1])
X = I * M + J
assert STEP == 65 and BABY == [1, 2, 4, 8, 16, 32, 64, 27, 54, 7]
assert GIANT == [3, 94, 50, 18, 59, 98, 7] and (I, J, X) == (6, 9, 69) and pow(G, X, P) == H

ALT = ("Two strips. The upper strip holds the baby steps 2 to the j modulo 101 for j from 0 to 9: 1, 2, 4, 8, 16, "
       "32, 64, 27, 54, 7. The lower strip holds the giant steps 3 times 65 to the i for i from 0 to 6: 3, 94, 50, "
       "18, 59, 98, 7. A line joins the last giant step 7 to the baby step 7 at j = 9, giving x = 69.")


@figure("t1-ord-bsgs", size=(FULL, 1.6), alt=ALT)
def strips(c):
    w = 0.5
    c.text((0.3, 0.25), r"baby steps $2^j$", pos="left", size="footnotesize")
    c.text((0.3, -0.75), r"giant steps $3 \cdot 65^i$", pos="left", size="footnotesize")
    for j, v in enumerate(BABY):
        x = 0.6 + j * w
        c.rounded_rect(x - 0.2, 0.13, x + 0.2, 0.37, 0.04, color="series1", width=0.4,
                       fill=tint("series1", 0.85 if j != J else 0.55))
        c.label((x, 0.25), str(v), pos="center", size="footnotesize")
        c.label((x, 0.5), rf"j={j}", pos="center", size="scriptsize", color="muted")
    for i, v in enumerate(GIANT):
        x = 0.6 + i * w
        c.rounded_rect(x - 0.2, -0.87, x + 0.2, -0.63, 0.04, color="series2", width=0.4,
                       fill=tint("series2", 0.85 if i != I else 0.55))
        c.label((x, -0.75), str(v), pos="center", size="footnotesize")
        c.label((x, -1.0), rf"i={i}", pos="center", size="scriptsize", color="muted")
    c.segment((0.6 + I * w, -0.63), (0.6 + J * w, 0.13), color="ink", width=0.7)
    c.text((0.6 + M * w - 0.1, -0.25), r"$x = 6 \cdot 10 + 9 = 69$", pos="right", size="footnotesize")
