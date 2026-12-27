"""D14, Chapter 10, fig:ipsp-cheat. The first message of the honest prover and of a liar in ex:ipsp-sum.

The program checks the sums at 0 and 1 and finds the common points, over the integers and modulo 101.
"""

from mhb.figlib import figure


def true(x):
    return 2 + x - x * x


def false(x):
    return 2 + 3 * x - 2 * x * x


assert true(0) + true(1) == 4 and false(0) + false(1) == 5
assert [x for x in range(101) if (true(x) - false(x)) % 101 == 0] == [0, 2]
assert false(7) % 101 == 26 and true(7) % 101 == 61

ALT = ("Two parabolas that open downward, over a horizontal axis x from minus 0.6 to 2.6. The solid coloured curve is the true polynomial 2 + x - x squared. "
       "The dashed curve is the false one, 2 + 3x - 2x squared. They meet at two marked points, at x = 0 with the value 2 and at x = 2 with the value 0. Between these points the dashed curve is higher, and outside it is lower.")


@figure("d14-ipsp-cheat", size=(4.2, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-0.6, 2.6, -2, 3.5, xlabel="x", ylabel="", xticks=[1, 2], yticks=[-2], over=0.15, zero="")
    c.function(true, -0.6, 2.5)
    c.function(false, -0.6, 2.42, color="ink", dash="dashed", width=1.1)
    for x in (0, 2):
        c.point((x, true(x)), r=2.3)
    c.label((0, 2), "2", pos="above left", size="footnotesize")
    c.label((1.25, false(1.25)), "2 + 3x - 2x^2", pos="above right", size="footnotesize")
    c.label((0.95, true(0.95) - 0.1), "2 + x - x^2", pos="below left", size="footnotesize", color="accent")
