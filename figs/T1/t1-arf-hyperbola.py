"""T1, Chapter 5, fig:arf-hyperbola. The hyperbola method for the lattice points under xy = 30.

The sum tau(1) + ... + tau(30) counts the points (d, e) with d, e >= 1 and de <= 30: there are 111. With s = 5, the
largest integer below sqrt 30, the points with d <= 5 (blue strip) and those with e <= 5 (the mirror strip) each number
30 + 15 + 10 + 7 + 6 = 68, and the 5 by 5 square where they overlap has 25 points. So the count is 2 * 68 - 25 = 111.
The program checks the three counts.
"""

from mhb.figlib import figure

X = 30
S = 5
PTS = [(d, e) for d in range(1, X + 1) for e in range(1, X + 1) if d * e <= X]
assert len(PTS) == 111 == sum(sum(1 for d in range(1, n + 1) if n % d == 0) for n in range(1, X + 1))
STRIP = [p for p in PTS if p[0] <= S]
assert len(STRIP) == 68 and sum(1 for p in PTS if p[0] <= S and p[1] <= S) == 25 and 2 * 68 - 25 == 111

ALT = ("Lattice points (d, e) with de at most 30, under the hyperbola de = 30, for d and e from 1 to 30. Points with "
       "d at most 5 are blue, points with e at most 5 are orange, and the 25 points of the 5 by 5 square where both "
       "hold are dark. All other points are in one of the two strips, since de at most 30 forces d or e at most 5.")


@figure("t1-arf-hyperbola", size=(2.9, 2.9), alt=ALT)
def hyp(c):
    c.axes(0, 31, 0, 31, xlabel="d", ylabel="e", xticks=[1, 5, 10, 20, 30], yticks=[1, 5, 10, 20, 30], over=1.5)
    c.function(lambda x: X / x, 30 / 31, 31, color="muted")
    c.polygon([(0.5, 0.5), (5.5, 0.5), (5.5, 5.5), (0.5, 5.5)], color="ink", width=0.5)
    for d, e in PTS:
        if d <= S and e <= S:
            col = "ink"
        elif d <= S:
            col = "series1"
        else:
            col = "series2"
        c.point((d, e), color=col, r=1.0)
    c.label((15, 2), "de = 30", pos="above right", size="scriptsize", color="muted")
