"""N1, Chapter 6, fig:int-bisection. Bisection for f(x) = x^3 - x - 1 on [1, 2].

(a) The graph of f on [1, 1.7]; on [1, 2] we have f(1) = -1 < 0 < 5 = f(2). The first three midpoints 1.5, 1.25 and 1.375 are marked
on the x-axis with the sign of f there. (b) The nested intervals [a_k, b_k] for k = 0 to 6, one bar per step; each
bar is the left or the right half of the bar above it, and the root 1.3247... lies in every bar. The program runs the
bisection, checks that f(a_k) < 0 <= f(b_k), and checks that the root lies in each interval.
"""

from mhb.figlib import FULL, figure, style


def f(x):
    return x ** 3 - x - 1


ROOT = 1.324717957244746
assert abs(f(ROOT)) < 1e-12

STEPS = [(1.0, 2.0)]
for _ in range(6):
    a, b = STEPS[-1]
    m = (a + b) / 2
    STEPS.append((m, b) if f(m) < 0 else (a, m))
assert all(f(a) < 0 <= f(b) and a < ROOT < b for a, b in STEPS)
assert STEPS[3] == (1.25, 1.375) and STEPS[6][1] - STEPS[6][0] == 1 / 64


@figure("n1-ivt-bisection", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt="Left: a rising cubic curve from below the x-axis at 1 to far above it at 2, crossing the axis near 1.32, with three midpoints marked. Right: seven horizontal bars, each half as long as the one above, all containing the root.")
def bisection(a, b):
    a.axes(1, 1.75, -1.2, 1.6, xlabel="x", ylabel="", xticks=[1, 1.5], yticks=[-1, 1], origin=(1, 0))
    a.function(f, 1, 1.7, color="accent")
    for k, m in enumerate((1.5, 1.25, 1.375)):
        a.segment((m, 0), (m, f(m)), color="muted", width=style.CONSTR, dash="dashed")
        a.point((m, f(m)), r=1.4)
        a.label((m, f(m)), "+" if f(m) > 0 else "-", pos="left" if f(m) > 0 else "below right", size="footnotesize")
    a.point((ROOT, 0), color="accent", hollow=True, r=1.6)
    a.caption = r"the first three midpoints"
    b.axes(1, 2.05, -6.7, 0.6, xlabel="x", ylabel="k", xticks=[1, 1.5, 2], yticks=[0, -1, -2, -3, -4, -5, -6], yticklabels=[str(k) for k in range(7)], origin=(1, -6.7))
    for k, (lo, hi) in enumerate(STEPS):
        b.segment((lo, -k), (hi, -k), color="accent", width=style.VECTOR)
        b.point((lo, -k), color="accent", r=1.0)
        b.point((hi, -k), color="accent", r=1.0)
    b.segment((ROOT, -6.5), (ROOT, 0.4), color="muted", width=style.CONSTR, dash="dashed")
    b.caption = r"the intervals $[a_k, b_k]$"
