"""A11, Chapter 2, fig:lnag-strict. The subgroups H = {(x, x^p)} and K = {(x, 0)} of G_a^2, drawn over the reals
with the exponent 3 in place of p.

The program checks that the two curves meet only at 0 (x^3 = 0 only for x = 0), and that both have the tangent line
y = 0 at 0: the derivative of x^3 at 0 is 0. In characteristic p the derivative p x^(p-1) of x^p is 0 everywhere,
so Lie H = k x 0 = Lie K while H and K meet in {0}.
"""

from mhb.figlib import FULL, figure

XS = [-1.15 + 0.02 * i for i in range(116)]
assert all((x ** 3 == 0) == (x == 0) for x in XS + [0.0])
hstep = 1e-6
assert abs(((hstep ** 3) - 0.0) / hstep) < 1e-9

ALT = ("The plane with its axes. A coloured cubic curve H through the origin, flat at the origin, and the horizontal "
       "axis K. They meet only at the origin, the black dot 0. A thick grey arrow along the horizontal axis from the "
       "origin is labelled Lie H = Lie K.")


@figure("a11-lnag-strict", size=(FULL * 0.6, 2.0), alt=ALT)
def strict(c):
    c.helper((0.0, -1.5), (0.0, 1.5))
    c.segment((-1.6, 0.0), (1.6, 0.0), width=1.0)
    c.arrow((0.0, 0.0), (0.9, 0.0), color="muted", width=2.2)
    c.curve([(x, x ** 3) for x in XS])
    c.point((0.0, 0.0), r=2.0)
    c.label((0.0, 0.0), "0", pos="above left", gap=4, halo=True)
    c.label((1.15, 1.15 ** 3), r"H = \{(x, x^p)\}", pos="right", color="accent")
    c.label((1.6, 0.0), r"K", pos="right")
    c.label((0.5, -0.3), r"\operatorname{Lie} H = \operatorname{Lie} K", pos="below right", size="footnotesize",
            color="muted")
