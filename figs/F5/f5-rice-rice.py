"""F5, Chapter 7, fig:rice-rice. The program P_{h(x)} in the proof of thm:rice-rice.

On an input y, P_{h(x)} first runs P_x on x and then runs P_a on y. The two outcomes are drawn on the right: if
x is in K, the function is phi_a, an element of A; if not, the function is defined nowhere, as is phi_u for the
program u = 22 of the proof. The program checks that 22 codes dec(0, 1), whose run on any input never halts.
"""

from f5kit import box, program_of, run

from mhb.figlib import FULL, figure, tint

assert program_of(22) == [("dec", 0, 1)]
assert all(not run(program_of(22), y, limit=1000)[0] for y in range(5))

ALT = ("A dashed frame marked P_h(x) holds two boxes in a row: run P_x on x, then run P_a on y. The input y enters "
       "the frame on the left and phi_a(y) leaves on the right. A loop arrow under the first box is marked: runs "
       "forever if x is not in K. Right, two lines: if x is in K then phi_h(x) = phi_a, so h(x) is in A; if x is "
       "not in K then phi_h(x) = phi_u, so h(x) is not in A.")


@figure("f5-rice-rice", size=(FULL, 1.5), alt=ALT)
def rice(c):
    c.view(-0.3, 9.6, -1.0, 0.75)
    c.rounded_rect(0.4, -0.75, 4.6, 0.5, 0.1, color="muted", width=0.5, dash="dashed")
    c.label((0.5, 0.5), "P_{h(x)}", pos="below right", size="scriptsize", color="muted")
    box(c, 0.7, -0.35, 2.3, 0.15, r"\text{run } P_x \text{ on } x", size="scriptsize", math=True)
    box(c, 2.8, -0.35, 4.3, 0.15, r"\text{run } P_a \text{ on } y", size="scriptsize", math=True, accent=True)
    c.arrow((-0.2, -0.1), (0.7, -0.1), width=0.5)
    c.label((-0.15, -0.1), "y", pos="above right", size="footnotesize")
    c.arrow((2.3, -0.1), (2.8, -0.1), width=0.5)
    c.label((2.55, -0.1), r"\text{halts}", pos="above", size="tiny")
    c.arrow((4.3, -0.1), (5.0, -0.1), width=0.5)
    c.label((5.0, -0.1), r"\varphi_a(y)", pos="right", size="scriptsize")
    c.path([(1.2, -0.35), (1.2, -0.6), (1.8, -0.6)], color="accent", width=0.5)
    c.arrow((1.8, -0.6), (1.8, -0.36), color="accent", width=0.5)
    c.label((1.85, -0.62), r"\text{runs forever if } x \notin K", pos="right", size="tiny", color="accent")
    c.label((6.0, 0.25), r"x \in K: \ \varphi_{h(x)} = \varphi_a, \text{ so } h(x) \in A", pos="right",
            size="scriptsize")
    c.label((6.0, -0.45), r"x \notin K: \ \varphi_{h(x)} = \varphi_u, \text{ so } h(x) \notin A", pos="right",
            size="scriptsize")
