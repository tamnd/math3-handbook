"""F5, Chapter 6, fig:halt-smn. The program Add and the program s^1_1(e_Add, 2) of alg:halt-smn.

The program builds the second listing with f5halt.smn, checks that it has 3 + 2 + 7 = 12 instructions, that R_4 is
the empty register of the block, and that it computes 2 + y for y <= 10. The arrows on the right of each listing are
the jumps of the dec instructions.
"""

from f5kit import ADD, run, show
from f5halt import smn

from mhb.figlib import FULL, figure, tint

Q = smn(ADD, 1, [2])
assert len(Q) == 12 and Q[:3] == [("dec", 1, 4), ("inc", 2), ("dec", 4, 1)]
assert all(run(Q, y)[0] and run(Q, y)[2] == 2 + y for y in range(11))

ALT = ("Two listings. Left, Add: 1 dec(1, 4), 2 inc(0), 3 dec(3, 1), 4 dec(2, 7), 5 inc(0), 6 dec(3, 4), 7 halt, "
       "with arrows for the jumps 1 to 4, 3 to 1, 4 to 7 and 6 to 4. Right, twelve instructions: a shaded block "
       "1 dec(1, 4), 2 inc(2), 3 dec(4, 1) that moves R_1 to R_2, a shaded block 4 inc(1), 5 inc(1) that writes 2, "
       "and then Add with every jump moved by 5: 6 dec(1, 9), 7 inc(0), 8 dec(3, 6), 9 dec(2, 12), 10 inc(0), "
       "11 dec(3, 9), 12 halt.")

RH = 0.21


def listing(c, x0, prog, title, shade=None):
    c.text((x0 + 0.6, 0.22), title, size="footnotesize")
    for i, ins in enumerate(prog):
        y = -RH * i
        if shade and shade(i):
            c.path([(x0 - 0.3, y + RH / 2), (x0 + 1.25, y + RH / 2), (x0 + 1.25, y - RH / 2),
                    (x0 - 0.3, y - RH / 2)], closed=True, color=None, fill=shade(i))
        c.label((x0, y), str(i + 1), pos="left", size="scriptsize", color="muted", gap=1.0)
        c.label((x0 + 0.05, y), r"\mathrm{" + show(ins).replace(", ", r",\,") + "}", pos="right",
                size="footnotesize", gap=0)
    jumps = [(i, ins[2] - 1) for i, ins in enumerate(prog) if ins[0] == "dec" and 1 <= ins[2] <= len(prog)]
    for k, (i, j) in enumerate(jumps):     # the jumps, as brackets to the right, four distances apart
        d = 0.1 + 0.07 * (k % 4)
        xa = x0 + 1.3
        c.path([(xa, -RH * i), (xa + d, -RH * i), (xa + d, -RH * j)], color="accent", width=0.5)
        c.arrow((xa + d, -RH * j), (xa + 0.02, -RH * j), color="accent", width=0.5)


@figure("f5-halt-smn", size=(FULL, 2.7), alt=ALT)
def smn_fig(c):
    c.view(-0.4, 5.6, -RH * 11 - 0.15, 0.35)
    listing(c, 0.2, ADD, "Add")
    pre = lambda i: tint("accent", 0.85) if i < 3 else (tint("accent", 0.93) if i < 5 else None)
    listing(c, 3.0, Q, "Add with the first input fixed to 2", shade=pre)
