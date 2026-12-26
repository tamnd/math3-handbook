"""T8, Chapter 11, fig:dmet-dimension. The Hausdorff dimension 2/tau of W(tau), and its measure.

For tau <= 2 the dimension and the measure are 1. The program checks the value 1/2 for tau = 4 of the example in Section 11.5.
"""

from mhb.figlib import figure


def dim(tau):
    return min(1.0, 2 / tau)


assert dim(2) == 1 and dim(4) == 0.5 and dim(1.5) == 1

ALT = ("The dimension of W(tau) over tau from 1 to 8. The curve is 1 up to tau = 2 and then falls like 2 over tau, through 1/2 at "
       "tau = 4. A dashed step shows the measure: 1 up to tau = 2 and 0 after it.")


@figure("t8-dmet-dimension", size=(4.0, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(0.4, 8.9, -0.2, 1.32)
    c.axes(1, 8.4, 0, 1.1, xlabel=r"\tau", ylabel="", xticks=[2, 4, 6, 8], yticks=[0.5, 1], yticklabels=[r"\frac12", "1"],
           origin=(1, 0), over=0.08, zero="")
    c.segment((1, 0.5), (4, 0.5), color="muted", width=0.4, dash="dashed")
    c.segment((4, 0), (4, 0.5), color="muted", width=0.4, dash="dashed")
    c.segment((2, 0), (2, 1), color="muted", width=0.4, dash="dotted")
    c.path([(1, 1), (2, 1)], color="series1", width=1.2)
    c.path([(2 + k / 20, dim(2 + k / 20)) for k in range(121)], color="series1", width=1.2)
    c.path([(1, 0.965), (2, 0.965)], color="series2", width=1.2, dash="dashed")
    c.path([(2, 0.012), (8, 0.012)], color="series2", width=1.2, dash="dashed")
    c.point((4, 0.5), color="series1", r=1.5)
    c.label((3.1, 2 / 3.1), r"\dim_H W(\tau) = \frac2\tau", pos="above right", color="series1", size="footnotesize")
    c.label((6.4, 0.02), r"\operatorname{leb}(W(\tau)) = 0", pos="above", color="series2", size="footnotesize")
