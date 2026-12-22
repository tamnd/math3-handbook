"""N9, Chapter 9, fig:phj-two-solutions. Two Lipschitz solutions with the data 0.

v = min(0, |x| - t/2). The program checks v_t + (v_x)^2/2 = 0 away from the lines x = 0 and |x| = t/2, and v(x, 0) = 0.
"""

from mhb.figlib import FULL, figure


def v(x, t):
    return min(0.0, abs(x) - t / 2)


H = 1e-6
for x, t in ((-1.5, 1), (-0.3, 1), (0.2, 1), (0.8, 2), (1.4, 2), (-0.7, 1.9)):
    vt, vx = (v(x, t + H) - v(x, t - H)) / (2 * H), (v(x + H, t) - v(x - H, t)) / (2 * H)
    assert abs(vt + vx * vx / 2) < 1e-8
assert all(v(k / 10, 0) == 0 for k in range(-20, 21)) and v(0, 2) == -1

TM = 2.4
ALT = ("Two panels. (a) The plane with a horizontal x axis and a vertical t axis. A shaded wedge opens upward from the "
       "origin, with a thick vertical line in its middle. Thin lines leave this middle line to both sides and end at the "
       "edges of the wedge. Outside, thin vertical lines rise to the edges. The numbers -1 and 1 stand in the two halves "
       "of the wedge, and 0 outside. (b) A horizontal graph at the height 0, and a graph with a sharp dip to -1 at x = 0.")


@figure("n9-phj-two-solutions", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(left, right):
    left.axes(-2.1, 2.1, 0, TM, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[], over=0.2)
    left.polygon([(0, 0), (TM / 2, TM), (-TM / 2, TM)], fill="series1!14", color="series1!14", width=0.3)
    for sgn in (-1, 1):
        for k in range(1, 6):
            t0 = k * 0.4
            t1 = min(2 * t0, TM)
            left.segment((0, t0), (sgn * (t1 - t0), t1), color="muted", width=0.6)
        for x in (0.2, 0.4, 0.6, 0.8, 1.0, 1.4, 1.8):
            left.segment((sgn * x, 0), (sgn * x, min(2 * x, TM)), color="muted", width=0.6)
        left.segment((0, 0), (sgn * TM / 2, TM), color="ink", width=1.0)
        left.label((sgn * 0.45, 1.7), "1" if sgn > 0 else "-1", pos="center", color="series1", halo=True)
        left.label((sgn * 1.6, 1.2), "0", pos="center", color="series1", halo=True)
    left.segment((0, 0), (0, TM), color="accent", width=1.6)
    left.label((0, TM), "t", pos="above", gap=3)
    right.axes(-2.1, 2.1, -1.3, 0.5, xlabel="x", ylabel="", xticks=[], yticks=[], over=0.2)
    right.segment((-2, 0), (2, 0), color="ink", width=1.6)
    right.path([(-2, 0), (-1, 0), (0, -1), (1, 0), (2, 0)], color="accent", width=1.6)
    right.label((-1.6, 0), "u = 0", pos="above", size="scriptsize", gap=3)
    right.label((0.5, -0.5), "v", pos="below right", color="accent", gap=2)
    right.label((0, -1), "-1", pos="below left", size="scriptsize", gap=2)
