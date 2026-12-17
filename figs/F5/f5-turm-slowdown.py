"""F5, Chapter 2, fig:turm-slowdown. What a second tape saves, and what the one-tape simulation costs.

Left, the steps on the input 0^n of the machine Pal with one tape, (n^2 + 3n + 4)/2, and of Pal2 with two tapes,
3n + 4. Right, the steps of the one-tape machine of thm:turm-multitape that simulates Pal2, against t^2 for the t =
3n + 4 steps of Pal2: from n = 4 on the simulation stays below t^2. The program runs the three machines (f5kit, after
examples/F5/tm), checks both formulas for n <= 40 and the bound for 4 <= n <= 40, and plots every fourth n.
"""

from f5kit import PAL, PAL2, multi_run, simulate_one_tape, tm_run

from mhb.figlib import FULL, figure

NS = list(range(0, 41))
ONE = [len(tm_run(PAL, "q0", "0" * n)) - 1 for n in NS]
TWO = [multi_run(PAL2, 2, "copy", "0" * n)[3] for n in NS]
SIM = [simulate_one_tape(PAL2, 2, "copy", "0" * n)[1] for n in NS]
assert all(ONE[n] == (n * n + 3 * n + 4) // 2 and TWO[n] == 3 * n + 4 for n in NS)
assert all(SIM[n] <= TWO[n] ** 2 for n in NS if n >= 4) and SIM[3] > TWO[3] ** 2
assert (ONE[40], TWO[40], SIM[40]) == (862, 124, 10795)

ALT = ("Two plots against n from 0 to 40. Left: the steps of the machine with one tape grow as a parabola to 862, "
       "those of the machine with two tapes as a line to 124. Right: the steps of the one-tape simulation of the "
       "machine with two tapes grow to 10 795, just under the dashed curve t squared, which reaches 15 376.")


def plot(c, x0, ys, sy, col, mark):
    pts = [(x0 + n * 0.06, ys[n] * sy) for n in NS]
    c.path(pts, color=col, width=1.0)
    for n in NS[::4]:
        c.point(pts[n], color=col, r=1.3, hollow=mark)


@figure("f5-turm-slowdown", size=(FULL, 2.6), alt=ALT)
def slowdown(c):
    sy = 2.0 / 900
    c.axes(0, 2.4, 0, 2.0, xlabel="n", ylabel="", xticks=[0, 1.2, 2.4], xticklabels=["0", "20", "40"],
           yticks=[k * 200 * sy for k in range(5)], yticklabels=[str(200 * k) for k in range(5)], zero="")
    plot(c, 0, ONE, sy, "accent", False)
    plot(c, 0, TWO, sy, "ink", True)
    c.label((2.45, ONE[40] * sy), r"\text{one tape}", pos="right", size="footnotesize", color="accent")
    c.label((2.45, TWO[40] * sy), r"\text{two tapes}", pos="right", size="footnotesize")
    c.label((0.1, 2.3), r"\text{steps of Pal and Pal2}", pos="right", size="small")
    x0, sy2 = 3.6, 2.0 / 16000
    c.axes(x0, x0 + 2.4, 0, 2.0, xlabel="n", ylabel="", xticks=[x0, x0 + 1.2, x0 + 2.4],
           xticklabels=["0", "20", "40"], yticks=[k * 4000 * sy2 for k in range(5)],
           yticklabels=[str(4000 * k) for k in range(5)], zero="", origin=(x0, 0))
    c.path([(x0 + n * 0.06, TWO[n] ** 2 * sy2) for n in NS], color="muted", width=0.8, dash="dashed")
    plot(c, x0, SIM, sy2, "accent", False)
    c.label((x0 + 2.45, TWO[40] ** 2 * sy2), r"t^2", pos="right", size="footnotesize", color="muted")
    c.label((x0 + 2.45, SIM[40] * sy2), r"\text{simulation}", pos="right", size="footnotesize", color="accent")
    c.label((x0 + 0.1, 2.3), r"\text{steps of the one-tape simulation}", pos="right", size="small")
