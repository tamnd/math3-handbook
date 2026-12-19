"""F5, Chapter 6, fig:halt-collatz. The number of steps of the Collatz map from n down to 1, for n = 1 to 1000.

The program iterates the map (f5halt.collatz) and checks the numbers of the caption: the most steps are 178, at
n = 871, and the run from 27 takes 111 steps with the peak 9232. It also checks the answer to chk:halt-practice: the
run from 6 takes 8 steps.
"""

from f5halt import collatz

from mhb.figlib import FULL, figure

NS = range(1, 1001)
T = {n: collatz(n)[0] for n in NS}
assert max(T.values()) == 178 and [n for n in NS if T[n] == 178] == [871]
assert collatz(27) == (111, 9232) and collatz(6)[0] == 8

ALT = ("A scatter plot of the number of steps against n from 1 to 1000. The points fill a band that rises slowly, "
       "from near 0 to about 100 for most n, with a few tall points. The highest, 178, is at n = 871, and the point "
       "for n = 27 at 111 is marked.")


@figure("f5-halt-collatz", size=(FULL * 0.9, 2.5), alt=ALT)
def collatz_fig(c):
    sx, sy = 4.2 / 1000, 2.0 / 180
    c.axes(0, 1000 * sx + 0.05, 0, 180 * sy, xlabel="n", ylabel=r"\text{steps}",
           xticks=[k * 200 * sx for k in range(6)], xticklabels=[str(200 * k) for k in range(6)],
           yticks=[k * 50 * sy for k in range(4)], yticklabels=[str(50 * k) for k in range(4)], zero="")
    for n in NS:
        if n not in (27, 871):
            c.point((n * sx, T[n] * sy), color="muted", r=0.45)
    for n in (27, 871):
        c.point((n * sx, T[n] * sy), color="accent", r=1.4)
        c.label((n * sx, T[n] * sy), rf"n = {n},\ {T[n]}", pos="above right" if n == 27 else "right",
                size="footnotesize", color="accent", halo=True)
