"""N24, Chapter 1, fig:volt-triangle. The domain of a Volterra kernel and the part of it that u(t) sees.

The kernel k(t, s) is given for 0 <= s <= t <= T. The value u(t0) of the solution depends on the kernel only in the
smaller triangle 0 <= s <= t <= t0. The integral in the equation for u(t0) runs over the vertical segment at t0.
"""

from mhb.figlib import FULL, figure

T, T0 = 1.0, 0.62
assert 0 < T0 < T

ALT = ("A right triangle under the diagonal s = t, for t from 0 to T. The part with t at most t zero is a smaller "
       "triangle with a darker colour. Its right side is a thick vertical segment from the axis to the diagonal.")


@figure("n24-volt-triangle", size=(FULL * 0.5, 2.35), alt=ALT)
def triangle(c):
    c.axes(0, 1.12, 0, 1.12, xlabel="t", ylabel="s", xticks=[T0, T], xticklabels=["t_0", "T"], yticks=[T0, T],
           yticklabels=["t_0", "T"], over=0.06)
    c.region([(0, 0), (T, 0), (T, T)], color="series1", k=0.88)
    c.region([(0, 0), (T0, 0), (T0, T0)], color="series1", k=0.7)
    c.segment((0, 0), (T, T), color="series1", width=1.0)
    c.segment((T, 0), (T, T), color="series1", width=1.0)
    c.helper((0, T0), (T0, T0))
    c.segment((T0, 0), (T0, T0), color="series2", width=2.0)
    c.label((0.45, 0.5), "s = t", pos="above left", size="scriptsize", color="series1", gap=3)
    c.label((0.41, 0.17), r"k", pos="center", size="footnotesize")
    c.label((0.8, 0.3), r"\text{not seen}", pos="center", size="scriptsize")
