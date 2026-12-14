"""N1, Chapter 2, fig:seq-sequence-plot. Two pictures of one sequence.

The sequence a_n = 1 + (-1)^(n+1)/n, that is 2, 1/2, 4/3, 3/4, 6/5, and so on. (a) Its first terms on a number line,
where they crowd round 1 from both sides and the order of the terms is lost. (b) The points (n, a_n) for n = 1 to
20 over the index axis, with a dashed line at 1; this picture keeps the order. The method: the program computes the
terms with exact fractions and checks the first four and that |a_n - 1| = 1/n.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def a(n):
    return 1 + Fraction((-1) ** (n + 1), n)


TERMS = [a(n) for n in range(1, 21)]
assert TERMS[:4] == [2, Fraction(1, 2), Fraction(4, 3), Fraction(3, 4)]
assert all(abs(t - 1) == Fraction(1, n) for n, t in enumerate(TERMS, start=1))
S = 2.4   # (a): centimetres per unit

ALT = ("Two panels. On the left, a number line from 0 to 2 with dots for the first terms of a sequence: 2, 1/2, 4/3, "
       "3/4 and more, which crowd round 1 from both sides; the first four are labelled a1 to a4. On the right, the "
       "same terms plotted as points above n = 1 to 20, alternating above and below a dashed horizontal line at "
       "height 1 and closing in on it.")


@figure("n1-sequence-plot", size=(FULL, 1.9), panels=2, ratios=(1, 1.2), aspect="auto", share=False, alt=ALT)
def sequence_plot(p, q):
    p.view(-0.3, 2.3 * S, -0.9, 0.9)
    p.path([(-0.2, 0), (2.25 * S, 0)], color="ink", width=style.AXIS, arrow="<->")
    for t in (0, 1, 2):
        p.tick((t * S, 0), (0, 1), length=4.0)
        p.label((t * S, 0), str(t), pos="below", size="footnotesize", gap=3)
    for n, t in enumerate(TERMS, start=1):
        p.point((float(t) * S, 0), r=1.6 if n <= 4 else 1.1, color="accent" if n <= 4 else "ink")
    for n, t in enumerate(TERMS[:4], start=1):
        p.label((float(t) * S, 0), f"a_{n}", pos="above", color="accent", size="footnotesize", gap=3)
    p.caption = "on the number line"
    q.axes(0, 20.5, 0, 2.2, xlabel="n", ylabel="a_n", xticks=[5, 10, 15, 20], yticks=[1, 2])
    q.segment((0, 1), (20.5, 1), color="muted", width=style.CTRL, dash="dashed")
    for n, t in enumerate(TERMS, start=1):
        q.point((n, float(t)), r=1.4, color="accent")
    q.caption = r"the points $(n, a_n)$"
