"""A6, Chapter 9, fig:flen-exchange. The exchange step of the Krull-Schmidt theorem, for j = 2.

Top: a bar split into M_1 and M'. Bottom: a bar split into N_1, N_2, N_3. The arrow phi goes from M_1 down to N_2
and the arrow psi goes back up, with the label alpha = psi phi. M_1 and N_2 are in the accent colour. On the right
the result M = N_2 + M'. The program checks the layout: the parts of each bar cover it with no gaps.
"""

from mhb.figlib import FULL, figure

TOP = [("M_1", 0.0, 2.0), ("M'", 2.0, 6.0)]
BOT = [("N_1", 0.0, 2.0), ("N_2", 2.0, 4.0), ("N_3", 4.0, 6.0)]
for parts in (TOP, BOT):
    assert parts[0][1] == 0.0 and parts[-1][2] == 6.0
    assert all(a[2] == b[1] for a, b in zip(parts, parts[1:]))

ALT = ("Two bars, one above the other. The top bar is split into M 1 and M prime, the bottom bar into N 1, N 2 and "
       "N 3. M 1 and N 2 are in the accent colour. An arrow phi goes from M 1 down to N 2, and an arrow psi goes "
       "from N 2 up to M 1, with the label alpha equals psi phi. On the right: M equals N 2 plus M prime.")

H, YT, YB = 0.5, 0.9, -0.6
HOT = {"M_1", "N_2"}


@figure("a6-flen-exchange", size=(FULL, 1.9), alt=ALT)
def exchange(c):
    for parts, y in ((TOP, YT), (BOT, YB)):
        for name, x0, x1 in parts:
            hot = name in HOT
            c.rounded_rect(x0 + 0.04, y, x1 - 0.04, y + H, 0.08, color="accent" if hot else "ink",
                           width=1.0 if hot else 0.6)
            c.label(((x0 + x1) / 2, y + H / 2), name, pos="center", size="footnotesize",
                    color="accent" if hot else "ink")
    c.label((-0.15, YT + H / 2), "M =", pos="left", size="footnotesize")
    c.label((-0.15, YB + H / 2), "M =", pos="left", size="footnotesize")
    c.arrow((1.2, YT - 0.05), (2.6, YB + H + 0.05), color="accent", width=0.7)
    c.arrow((3.0, YB + H + 0.05), (1.6, YT - 0.05), color="accent", width=0.7)
    c.label((0.9, 0.2), r"\varphi = q_2|_{M_1}", pos="left", size="footnotesize", color="accent")
    c.label((2.75, 0.55), r"\psi = \pi|_{N_2}", pos="right", size="footnotesize", color="accent")
    c.label((6.3, YT + H / 2), r"\alpha = \psi\varphi \in \operatorname{Aut}(M_1)", pos="right", size="footnotesize")
    c.label((6.3, YB + H / 2), r"M = N_2 \oplus M'", pos="right", size="footnotesize", color="accent")
