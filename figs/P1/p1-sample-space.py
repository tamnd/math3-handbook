"""P1, Chapter 1, fig:ps-sample-space. The 36 outcomes of two dice, and two events as sets of outcomes.

Each outcome (i, j) is a square: i is the first die (across), j the second (up). The event A, "the sum is 7", is the
six shaded squares on a diagonal. The event B, "the first die shows 6", is the column in the frame. The program
counts both events and their meet.
"""

from mhb.figlib import WIDE, figure, tint

OMEGA = [(i, j) for i in range(1, 7) for j in range(1, 7)]
A = {(i, j) for (i, j) in OMEGA if i + j == 7}
B = {(i, j) for (i, j) in OMEGA if i == 6}
assert len(OMEGA) == 36 and len(A) == 6 and len(B) == 6 and A & B == {(6, 1)}

ALT = ("A six by six grid of squares; the first die runs across from 1 to 6 and the second die up from 1 to 6. The "
       "six squares with sum 7 run on a diagonal from the top left to the bottom right and are shaded; they form "
       "the event A. The column of the first die equal to 6 is framed; it is the event B. The two events share the "
       "square (6, 1).")

S = 0.36


@figure("p1-sample-space", size=(WIDE, 2.6), alt=ALT)
def sample_space(c):
    for (i, j) in OMEGA:
        x, y = (i - 1) * S, (j - 1) * S
        fill = tint("accent", 0.7) if (i, j) in A else "white"
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], fill=fill, color="muted", width=0.4)
        c.point((x + S / 2, y + S / 2), r=1.2, color="ink")
    c.rounded_rect(5 * S - 0.05, -0.05, 6 * S + 0.05, 6 * S + 0.05, 0.06, color="ink", width=1.0)
    for k in range(1, 7):
        c.label(((k - 0.5) * S, 0), str(k), pos="below", size="footnotesize", gap=3)
        c.label((0, (k - 0.5) * S), str(k), pos="left", size="footnotesize", gap=3)
    c.text((3 * S, -0.45), "first die", size="footnotesize")
    c.text((-0.2, 3 * S), "second die", size="footnotesize", pos="left")
    c.label((6 * S + 0.1, 5.5 * S), "B", pos="right")
    c.label((0.5 * S, 6 * S), "A", pos="above", color="accent", gap=3)
    c.label((6 * S + 0.1, 0.5 * S), r"A \cap B = \{(6, 1)\}", pos="right", size="footnotesize")
    c.label((0, 6 * S), r"\Omega", pos="above left", gap=3)
