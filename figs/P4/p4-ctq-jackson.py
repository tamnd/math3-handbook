"""P4, Chapter 6, fig:ctq-jackson. The network of the example, with its rates per hour.

The outside rates are (36, 0, 3), and r12 = 1/4, r23 = 1/2, r31 = 1/2. The program solves the traffic equations exactly
and checks the flows on all arrows: (40, 10, 8) through the stations, and as much out of the network as into it.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

ALPHA = [Fr(36), Fr(0), Fr(3)]
R = {(0, 1): Fr(1, 4), (1, 2): Fr(1, 2), (2, 0): Fr(1, 2)}
LAM = [Fr(40), Fr(10), Fr(8)]
assert all(LAM[j] == ALPHA[j] + sum(LAM[i] * r for (i, k), r in R.items() if k == j) for j in range(3))
OUT = [LAM[i] * (1 - sum(r for (k, _), r in R.items() if k == i)) for i in range(3)]
assert OUT == [30, 5, 4] and sum(OUT) == sum(ALPHA)

if __name__ == "__main__":
    print("out of the network:", ", ".join(map(str, OUT)))

ALT = ("Three boxes in a triangle. Station 1, the help desk, gets 36 per hour from outside and 4 from station 3. It "
       "sends 10 to station 2, the technicians, and 30 out. Station 2 sends 5 to station 3, the billing office, and 5 "
       "out. Station 3 also gets 3 from outside, and sends 4 to station 1 and 4 out.")
W, H = 0.95, 0.33
BOX = [((-2.5, 0.8), "1: help desk", 40), ((2.5, 0.8), "2: technicians", 10), ((0.0, -1.0), "3: billing", 8)]


@figure("p4-ctq-jackson", size=(FULL, 2.3), aspect="equal", alt=ALT)
def jackson(c):
    c.view(-4.9, 4.9, -1.75, 1.75)
    for (x, y), name, lam in BOX:
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.1, color="series1", width=0.9)
        c.text((x, y + 0.13), name, size="footnotesize")
        c.label((x, y - 0.14), rf"\lambda_{name[0]} = {lam}", pos="center", size="scriptsize")

    def flow(p, q, value, at, color="ink"):
        c.path([p, q], color=color, width=0.7, arrow="->")
        c.label(at, str(value), pos="center", size="footnotesize", color=color)

    flow((-2.5 + W, 0.8), (2.5 - W, 0.8), LAM[0] * R[0, 1], (0, 0.98))
    flow((2.0, 0.8 - H), (0.55, -1 + H), LAM[1] * R[1, 2], (1.5, -0.12))
    flow((-0.55, -1 + H), (-2.0, 0.8 - H), LAM[2] * R[2, 0], (-1.5, -0.12))
    flow((-4.7, 0.8), (-2.5 - W, 0.8), ALPHA[0], (-4.1, 0.98), "series2")
    flow((-2.5, 0.8 + H), (-2.5, 1.7), OUT[0], (-2.25, 1.4), "series3")
    flow((2.5 + W, 0.8), (4.7, 0.8), OUT[1], (4.1, 0.98), "series3")
    flow((-2.2, -1.0), (-W, -1.0), ALPHA[2], (-1.6, -0.82), "series2")
    flow((W, -1.0), (2.2, -1.0), OUT[2], (1.6, -0.82), "series3")
