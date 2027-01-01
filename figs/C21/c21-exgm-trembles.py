"""C21, Chapter 5, fig:exgm-trembles. Why (Out, F) in the entry game is not a perfect equilibrium.

If the entrant plays In by mistake with the probability epsilon, the incumbent gets 2 after Out, -1 from F after In
and 1 from A after In. So F gives 2(1 - epsilon) - epsilon and A gives 2(1 - epsilon) + epsilon. The two lines meet
at epsilon = 0 with the value 2, and for every epsilon > 0 the line of A is above the line of F, by 2 epsilon. The
program computes both payoffs from the payoffs of the entry game and checks this.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

OUT, F_PAY, A_PAY = 2, -1, 1     # the payoffs of the incumbent after Out, (In, F) and (In, A)


def u_F(e):
    return (1 - e) * OUT + e * F_PAY


def u_A(e):
    return (1 - e) * OUT + e * A_PAY


EPS = [Fr(k, 100) for k in range(41)]
assert all(u_F(e) == 2 * (1 - e) - e and u_A(e) == 2 * (1 - e) + e for e in EPS)
assert u_F(0) == u_A(0) == 2
assert all(u_A(e) - u_F(e) == 2 * e > 0 for e in EPS[1:])

E1 = 0.4
ALT = ("Two lines over epsilon from 0 to 0.4. The line of A goes from 2 down to 1.6, and the line of F goes from 2 "
       "down to 0.8. They meet at epsilon 0 at the height 2, and for every larger epsilon the line of A is above "
       "the line of F.")


@figure("c21-exgm-trembles", size=(3.2, 2.0), aspect="auto", alt=ALT)
def trembles(p):
    p.view(-0.07, 0.5, -0.3, 2.62)
    p.axes(0, E1, 0, 2.4, xlabel=r"\varepsilon", ylabel="", xticks=[0.1, 0.2, 0.3, 0.4], yticks=[1, 2],
           over=0.03)
    p.function(lambda e: float(u_A(Fr(e).limit_denominator(10 ** 6))), 0, E1, color="accent")
    p.function(lambda e: float(u_F(Fr(e).limit_denominator(10 ** 6))), 0, E1, color="ink", width=0.8)
    p.label((E1, float(u_A(Fr(2, 5)))), "A", pos="right", color="accent", gap=3)
    p.label((E1, float(u_F(Fr(2, 5)))), "F", pos="right", gap=3)
    p.point((0, 2))
